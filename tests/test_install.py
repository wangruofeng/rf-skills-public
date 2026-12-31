"""Check the distribution from a directory outside this repository."""
import re
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = sorted((ROOT / "skills").glob("*/SKILL.md"))


def snapshot(folder):
    return {p.relative_to(folder): p.read_bytes() for p in folder.rglob("*")
            if p.is_file() and p.name != ".DS_Store" and "__pycache__" not in p.parts}


class Installation(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.project = Path(tmp.name) / "project with spaces"
        self.project.mkdir()
        self.dest = self.project / ".agents/skills"

    def install(self, *args, success=True):
        result = subprocess.run(["sh", ROOT / "install.sh", self.project, *args],
                                cwd=self.project, capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, success, result.stderr)

    def test_install_and_preserve_edits(self):
        self.assertTrue(SKILLS)
        self.install()
        for entry in SKILLS:
            name = entry.parent.name
            expected = snapshot(entry.parent)
            expected[Path("LICENSE")] = (ROOT / "LICENSE").read_bytes()
            self.assertEqual(snapshot(self.dest / name), expected)
        (self.dest / SKILLS[0].parent.name / "SKILL.md").write_text("local edit")
        saved = snapshot(self.dest)
        self.install(success=False)
        self.assertEqual(saved, snapshot(self.dest))

    def test_invalid_selection_and_link(self):
        self.install("../other", success=False)
        self.assertFalse(self.dest.exists())
        (self.project / ".agents").symlink_to(self.project.parent, target_is_directory=True)
        self.install(success=False)
        self.assertFalse((self.project.parent / "skills").exists())

    def test_docs_and_names(self):
        for entry in SKILLS:
            name = entry.parent.name
            self.assertIn("name: " + name, entry.read_text().splitlines())
            config = entry.parent / "agents/openai.yaml"
            if config.exists():
                self.assertIn("$" + name + " ", config.read_text())
        for file in [ROOT / "README.md", ROOT / "README.en.md", *ROOT.glob("skills/**/*.md")]:
            body = file.read_text()
            for link in re.findall(r"\]\(([^)]+)\)", body):
                if link.startswith("#"):
                    self.assertIn("## " + link[1:], body.lower())
                elif not link.startswith(("http:", "https:")):
                    self.assertTrue((file.parent / link).exists(), link)

    def test_individual_skills_and_batch_conflicts(self):
        self.assertEqual(len(SKILLS), 4)
        for entry in SKILLS:
            original = self.project
            self.project = original / entry.parent.name
            self.project.mkdir()
            self.dest = self.project / ".agents/skills"
            self.install(entry.parent.name)
            before = snapshot(self.dest)
            self.install(success=False)
            self.assertEqual(before, snapshot(self.dest))
            self.assertEqual([x.name for x in self.dest.iterdir()], [entry.parent.name])
            self.project = original
