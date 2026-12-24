# SPDX-License-Identifier: CERN-OHL-W-2.0
"""Inspect the two USB bench image pairs without opening a serial device."""
import argparse
import json
from pathlib import Path
import re
import subprocess


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check(root):
    pin = (root / "decoder/protocol.rev").read_text().strip()
    require(re.fullmatch("[0-9a-f]{40}", pin), "Invalid protocol revision")
    rows = []
    for role, target in (("decoder", "esp32c3"), ("throttle", "esp32s3")):
        app = root / role
        require((app / "protocol.rev").read_text().strip() == pin,
                "Different protocol pins")
        revision = subprocess.check_output(
            ["git", "-C", app, "rev-parse", "HEAD"], text=True).strip()
        previous = None
        for profile in ("pairing", "wireless"):
            build = app / f"build-{target}-{profile}"
            label = f"{role} {profile}"
            meta = json.loads((build / "project_description.json").read_text())
            flash = json.loads((build / "flasher_args.json").read_text())
            require(meta["project_name"] == f"railruntime_{role}_{profile}" and
                    meta["target"] == flash["extra_esptool_args"]["chip"] == target,
                    f"{label}: unexpected role, target or profile")
            config = (build / "sdkconfig").read_text().splitlines()
            for setting in ("ESP_CONSOLE_UART_DEFAULT=y", "ESP_CONSOLE_UART_NUM=0",
                            "ESP_CONSOLE_UART_BAUDRATE=115200"):
                require("CONFIG_" + setting in config, f"{label}: check {setting}")
            require(flash["app"]["file"] == meta["app_bin"] ==
                    flash["flash_files"][flash["app"]["offset"]],
                    f"{label}: application file mismatch")
            binary = (build / meta["app_bin"]).read_bytes()
            require(meta["project_name"].encode() + b"\0" in binary,
                    f"{label}: incorrect application binary")
            for expected in (revision, pin):
                require(expected.encode() + b"\0" in binary,
                        f"{label}: missing clean revision {expected}")
            table = flash["partition-table"]
            partitions = (build / table["file"]).read_bytes()
            require(partitions and flash["flash_files"][table["offset"]] == table["file"],
                    f"{label}: missing or unexpected partition table")
            layout = (flash["flash_settings"], table["offset"], partitions,
                      flash["app"]["offset"])
            require(previous is None or previous == layout,
                    f"{label}: flash settings or partition layout changed")
            previous = layout
            rows.append(f"{label} {target} {meta['git_revision']} {len(binary)} bytes {revision}")
    return [f"Protocol {pin}", *rows]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="directory containing decoder and throttle")
    try:
        print(*check(parser.parse_args().root), sep="\n")
    except (OSError, subprocess.CalledProcessError, KeyError, ValueError) as error:
        parser.error(str(error))
