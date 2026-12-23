"""Installer and bundled selector catalogue checks on synthetic fixtures."""

import contextlib
import io
import json
import shutil
import sys
import unittest
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from _common import frontmatter, load_catalog, skill_path
from build_index import SELECTOR_CATALOG, build
from install_skills import install

SELECTOR = {"id": 0, "name": "NFR Selector", "slug": "nfr-selector",
            "aliases": [], "category": "Orchestration", "status": "draft"}


class InstallTests(unittest.TestCase):
    def setUp(self):
        self.root = ROOT / (".install-test-" + uuid.uuid4().hex)
        self.root.mkdir()
        self.addCleanup(self.clean)
        shutil.copyfile(ROOT / "nfr-list.json", self.root / "nfr-list.json")
        (self.root / "selector.json").write_text(json.dumps(SELECTOR), encoding="utf-8")
        self.catalog = load_catalog(self.root)
        self.dest = self.root / "installed"
        for row in (SELECTOR, self.catalog[14], self.catalog[74]):
            self.write_skill(row)

    def clean(self):
        target = self.root.resolve()
        if target.parent != ROOT.resolve() or not target.name.startswith(".install-test-"):
            raise ValueError("Refusing to clean a path outside this test workspace")
        shutil.rmtree(target)

    def write_skill(self, row):
        path = skill_path(self.root, row)
        (path.parent / "references").mkdir(parents=True)
        path.write_text(f"---\nname: {row['slug']}\ndescription: Use when testing {row['slug']} fixtures.\n---\n# x\n",
                        encoding="utf-8")
        (path.parent / "references" / "example.md").write_text("# Example\n", encoding="utf-8")

    def test_installs_each_skill_under_its_name_with_references(self):
        errors, count = install(self.root, self.dest)
        self.assertEqual((errors, count), ([], 3))
        for slug in ("nfr-selector", "availability", "privacy"):
            manifest = self.dest / slug / "SKILL.md"
            self.assertEqual(frontmatter(manifest.read_text(encoding="utf-8"))[0]["name"], slug)
            self.assertTrue((self.dest / slug / "references" / "example.md").is_file())
        self.assertFalse((self.dest / "015-availability").exists())

    def test_only_dry_run_and_overwrite_protection(self):
        self.assertEqual(install(self.root, self.dest, only="15", dry_run=True), ([], 1))
        self.assertFalse(self.dest.exists())
        self.assertEqual(install(self.root, self.dest, only="15"), ([], 1))
        self.assertEqual(sorted(p.name for p in self.dest.iterdir()), ["availability"])
        errors, count = install(self.root, self.dest, only="15")
        self.assertEqual(count, 0)
        self.assertIn("--force", errors[0])
        (self.dest / "availability" / "stale.md").write_text("old", encoding="utf-8")
        self.assertEqual(install(self.root, self.dest, only="15", force=True), ([], 1))
        self.assertFalse((self.dest / "availability" / "stale.md").exists())

    def test_force_never_replaces_unrelated_directories(self):
        foreign = self.dest / "privacy"
        foreign.mkdir(parents=True)
        (foreign / "notes.txt").write_text("keep", encoding="utf-8")
        errors, count = install(self.root, self.dest, force=True)
        self.assertEqual(count, 0)
        self.assertIn("refusing", errors[0])
        self.assertEqual((foreign / "notes.txt").read_text(encoding="utf-8"), "keep")
        self.assertFalse((self.dest / "availability").exists())

    def test_unknown_ids_are_rejected(self):
        with self.assertRaises(ValueError):
            install(self.root, self.dest, only="999")

    def test_selector_catalogue_bundles_every_authored_description(self):
        with contextlib.redirect_stdout(io.StringIO()):
            build(self.root)
            first = (self.root / SELECTOR_CATALOG).read_bytes()
            build(self.root)
        self.assertEqual(first, (self.root / SELECTOR_CATALOG).read_bytes())
        text = first.decode()
        self.assertIn("- `availability` (", text)
        self.assertIn("Use when testing privacy fixtures.", text)
        self.assertNotIn("`nfr-selector`", text)
        self.assertEqual(text.count("\n- `"), 2)
        self.assertLess(text.count("\n"), 150)


if __name__ == "__main__":
    unittest.main()
