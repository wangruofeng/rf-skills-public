import importlib.util
import struct
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/rf-svg-site-assets/scripts/generate_site_assets.py"
SOURCE = ROOT / "examples/mark.svg"


class Assets(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = Path(tmp.name)

    def generate(self, source=SOURCE, brand="Field Notes", success=True):
        result = subprocess.run([sys.executable, SCRIPT, source, "--output-dir",
                                 self.out, "--brand", brand, "--tagline", "A < B & C"],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, success, result.stderr)

    def test_special_characters_and_existing_temp_name(self):
        marker = self.out / ".maskable-icon.svg"
        marker.write_text("keep")
        label = 'Research & Design <中文> "Q"'
        self.generate(brand=label)
        self.assertEqual(marker.read_text(), "keep")
        svg = ET.parse(self.out / "og-image.svg")
        self.assertEqual(svg.findtext("{*}title"), label)
        self.assertIn(label.upper(), [e.text for e in svg.findall("{*}text")])
        self.assertEqual(len(list(self.out.glob("*.png"))), 7)
        png = (self.out / "og-image.png").read_bytes()
        self.assertEqual(struct.unpack(">II", png[16:24]), (1200, 630))

    def test_source_collision(self):
        target = self.out / "og-image.svg"
        target.write_bytes(SOURCE.read_bytes())
        self.generate(target, success=False)
        self.assertEqual(target.read_bytes(), SOURCE.read_bytes())
        self.assertEqual(len(list(self.out.iterdir())), 1)

    def test_symlink_and_failed_render_leave_existing_files(self):
        old = self.out / "favicon-16.png"
        old.write_bytes(b"keep")
        link = self.out / "og-image.png"
        link.symlink_to(old)
        self.generate(success=False)
        self.assertTrue(link.is_symlink())
        link.unlink()
        self.generate(brand="long " * 300, success=False)
        self.assertEqual(old.read_bytes(), b"keep")
        self.assertEqual(list(self.out.iterdir()), [old])

    def test_rollback_if_replace_fails(self):
        spec = importlib.util.spec_from_file_location("generator", SCRIPT)
        generator = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(generator)
        stage = self.out / "stage"
        stage.mkdir()
        for name in generator.OUTPUTS:
            (stage / name).write_text("new")
        first = self.out / generator.OUTPUTS[0]
        first.write_text("old")
        replace = Path.replace

        def fail_third(path, target):
            if path == stage / generator.OUTPUTS[2]:
                raise OSError("simulated write failure")
            return replace(path, target)

        with patch.object(Path, "replace", fail_third), self.assertRaises(OSError):
            generator.publish(stage, self.out)
        self.assertEqual(first.read_text(), "old")
        self.assertFalse((self.out / generator.OUTPUTS[1]).exists())
