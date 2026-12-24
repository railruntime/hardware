# SPDX-License-Identifier: CERN-OHL-W-2.0
"""Run with python3 -B -m unittest discover -s prototype from hardware."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from check_images import check


class ImageTests(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.root = Path(work.name)
        for role, target in (("decoder", "esp32c3"), ("throttle", "esp32s3")):
            app = self.root / role
            app.mkdir()
            (app / "protocol.rev").write_text("a" * 40)
            for profile in ("pairing", "wireless"):
                build = app / f"build-{target}-{profile}"
                build.mkdir()
                name = f"railruntime_{role}_{profile}"
                (build / "project_description.json").write_text(json.dumps({
                    "project_name": name, "app_bin": "app.bin", "target": target,
                    "git_revision": "test"}))
                (build / "flasher_args.json").write_text(json.dumps({
                    "extra_esptool_args": {"chip": target}, "flash_settings": {},
                    "flash_files": {"0x8000": "table.bin", "0x10000": "app.bin"},
                    "app": {"offset": "0x10000", "file": "app.bin"},
                    "partition-table": {"offset": "0x8000", "file": "table.bin"}}))
                (build / "sdkconfig").write_text(
                    "CONFIG_ESP_CONSOLE_UART_DEFAULT=y\nCONFIG_ESP_CONSOLE_UART_NUM=0\n"
                    "CONFIG_ESP_CONSOLE_UART_BAUDRATE=115200\n")
                (build / "app.bin").write_bytes(
                    name.encode() + b"\0" + b"a"*40 + b"\0" + b"b"*40 + b"\0")
                (build / "table.bin").write_bytes(b"sample")
        self.endpoint = self.root / "decoder/build-esp32c3-wireless"
        git = patch("check_images.subprocess.check_output", return_value="b" * 40)
        git.start()
        self.addCleanup(git.stop)

    def test_pair(self):
        self.assertEqual(len(check(self.root)), 5)

    def test_mixed_pins(self):
        (self.root / "throttle/protocol.rev").write_text("c" * 40)
        with self.assertRaisesRegex(ValueError, "Different protocol"):
            check(self.root)

    def test_swapped_profile(self):
        other = self.root / "decoder/build-esp32c3-pairing/app.bin"
        (self.endpoint / "app.bin").write_bytes(other.read_bytes())
        with self.assertRaisesRegex(ValueError, "incorrect application"):
            check(self.root)

    def test_partition_change(self):
        (self.endpoint / "table.bin").write_bytes(b"changed")
        with self.assertRaisesRegex(ValueError, "layout changed"):
            check(self.root)

    def test_modified_source(self):
        image = self.endpoint / "app.bin"
        image.write_bytes(image.read_bytes()[:-1] + b"-dirty\0")
        with self.assertRaisesRegex(ValueError, "missing clean revision"):
            check(self.root)
