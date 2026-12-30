"""Adapt the pinned hardware status plugins to ZWRT's PON telemetry."""

import sys
from pathlib import Path


ZWRT_OPTICAL_READER = r"""function read_zwrt_optical(optical) {
	if (!access('/usr/sbin/zte-ponctl', 'x'))
		return false;

	let proc = popen('/usr/sbin/zte-ponctl status-json 2>/dev/null', 'r');
	if (!proc)
		return false;

	let out = proc.read('all');
	proc.close();
	if (!out)
		return false;

	let snap;
	try {
		snap = json(trim(out));
	} catch (e) {
		return false;
	}

	let driver = snap?.driver;
	if (driver?.present !== true)
		return false;

	let modes = {
		'10gepon': 'epon-10g-1g',
		'10gepon_sym': 'epon-10g-10g',
		'epon': 'epon-1g'
	};
	optical.available = true;
	optical.configured_mode = modes[driver.mode] || driver.mode || '';
	optical.active_mode = driver.initialized === '1' ? optical.configured_mode : '';
	optical.optical_signal = driver.rx_los === '0';
	optical.xgtc_sync = driver.ds_synced === '1';
	optical.onu_state = driver.onu_state_num;
	optical.onu_state_name = driver.onu_state;
	optical.service_ready = driver.service_ready === '1';
	optical.omci_rx = int(driver.omci_rx_cnt);
	optical.omci_tx = int(driver.omci_tx_cnt);

	let ddm = snap.optical;
	if (ddm?.ddm_valid === true) {
		optical.diag_ok = true;
		optical.rx_dbm = ddm.rx_power_dbm;
		optical.tx_dbm = ddm.tx_power_dbm;
		optical.temp_c = ddm.temp_c;
		optical.voltage_v = ddm.vcc_v;
	}

	return true;
}

"""


def adapt_backend(path):
    source = path.read_text()
    legacy_optical_reader = "function read_ponctl_fallback(optical) {"
    optical_defaults_end = "\t\tomci_tx: 0\n\t};\n"
    legacy_ports = "let defaults = [ 'pon0', 'lan1', 'lan2', 'lan3', 'lan4' ];"
    legacy_port_check = "name == 'pon0', port_hw_bytes"
    replacements = {
        legacy_optical_reader: ZWRT_OPTICAL_READER + legacy_optical_reader,
        optical_defaults_end: optical_defaults_end + "\n\tif (read_zwrt_optical(optical))\n\t\treturn optical;\n",
        legacy_ports: (
            "let pon = access('/sys/class/net/pon') ? 'pon' : 'pon0';\n"
            "\tlet defaults = [ pon, 'lan1', 'lan2', 'lan3', 'lan4' ];"
        ),
        legacy_port_check: "name == pon, port_hw_bytes",
    }
    for before, after in replacements.items():
        if source.count(before) != 1:
            raise SystemExit(f"{path}: expected one occurrence of {before!r}")
        source = source.replace(before, after, 1)
    path.write_text(source)


package_dir = Path(sys.argv[1])
for soc in ("zx279132", "zx279133"):
    adapt_backend(package_dir / f"luci-app-{soc}-hw/root/usr/share/rpcd/ucode/{soc}-hw.uc")
