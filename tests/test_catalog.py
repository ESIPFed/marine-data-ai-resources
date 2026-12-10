"""Checks for lossless table generation and invalid catalog records."""

import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from catalog import ROOT, load_catalog, render_readme, validate_catalog, table


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.data = load_catalog()

    def test_generated_tables_are_current_and_idempotent(self):
        text = (ROOT / "data-facilities/README.md").read_text(encoding="utf-8")
        self.assertEqual(render_readme(text, self.data), text)
        self.assertEqual(render_readme(render_readme(text, self.data), self.data), text)

    def test_generation_preserves_handwritten_content(self):
        text = "My own introduction\n<!-- catalog:facility:start -->old<!-- catalog:facility:end -->\nMy own note\n<!-- catalog:discovery:start -->old<!-- catalog:discovery:end -->\nMy own footer"
        result = render_readme(text, self.data)
        self.assertTrue(result.startswith("My own introduction\n"))
        self.assertIn("\nMy own note\n", result)
        self.assertTrue(result.endswith("My own footer"))

    def test_duplicate_ids_are_rejected(self):
        self.data["resources"].append(copy.deepcopy(self.data["resources"][0]))
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            validate_catalog(self.data)

    def test_unsafe_links_are_rejected(self):
        self.data["resources"][0]["links"][0]["url"] = "javascript:alert(1)"
        with self.assertRaisesRegex(ValueError, "HTTP"):
            validate_catalog(self.data)

    def test_missing_profile_is_rejected(self):
        self.data["resources"][0]["profile_path"] = "data-facilities/not-a-profile.md"
        with self.assertRaisesRegex(ValueError, "does not exist"):
            validate_catalog(self.data)

    def test_profile_cannot_escape_repository(self):
        self.data["resources"][0]["profile_path"] = "data-facilities/../../outside.md"
        with self.assertRaisesRegex(ValueError, "profile_path"):
            validate_catalog(self.data)

    def test_text_cannot_break_table_rows(self):
        self.data["resources"][0]["name"] = "A | B\nC"
        result = table(self.data, "facility")
        self.assertIn("A \\| B C", result)
        self.assertEqual(len(result.splitlines()), 2 + sum(r["kind"] == "facility" for r in self.data["resources"]))

    def test_ambiguous_markers_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "pair"):
            render_readme("<!-- catalog:facility:start -->", self.data)


if __name__ == "__main__":
    unittest.main()
