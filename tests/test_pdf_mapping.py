"""Offline behavior checks for page preservation and decisions."""

import importlib.util
import json
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"
INVENTORY = ROOT / "skills/pdf-page-inventory/scripts/inventory_pages.py"
MAPPING = ROOT / "skills/pdf-slide-mapping/scripts/map_slides.py"


def load(script):
    spec = importlib.util.spec_from_file_location(script.stem, script)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


inventory = load(INVENTORY).inventory
render_brief = load(MAPPING).render_brief


def sample(mode="editable-rebuild", page=1, lines=(1,)):
    return {
        "title": "Planning brief",
        "slides": [{"title": "Footnote", "page": page, "mode": mode, "reason": "Confirm the source", "evidence_lines": list(lines)}],
    }


class InventoryTests(unittest.TestCase):
    def test_internal_blank_page_keeps_page_number(self):
        pages = inventory("First\f\fThird\f", "Example")["pages"]
        self.assertEqual([page["heading"] for page in pages], ["First", None, "Third"])

    def test_trailing_blank_pages_and_sentinel(self):
        pages = inventory("First\f\f", "Example")["pages"]
        self.assertEqual([page["heading"] for page in pages], ["First", None])

    def test_whitespace_page_without_sentinel_is_retained(self):
        pages = inventory("First\f \n", "Example")["pages"]
        self.assertEqual([page["heading"] for page in pages], ["First", None])

    def test_preserves_line_numbers_and_marks_cues(self):
        lines = inventory("Header\n\nTable 1. Dataset\n[2] Only 30 days\nFig. 3. Ramp", "Example")["pages"][0]["lines"]
        self.assertEqual([(i["line"], i["cue"]) for i in lines], [(1, None), (3, "table"), (4, "note"), (5, "figure")])

    def test_fixture_cli(self):
        output = subprocess.check_output([
            sys.executable, "-B", str(INVENTORY), str(EXAMPLES / "pickup-pilot.txt"),
            "--document", "Synthetic library pickup pilot",
        ])
        self.assertEqual(output, (EXAMPLES / "pickup-inventory.json").read_bytes())


class MappingTests(unittest.TestCase):
    def test_mode_page_image_does_not_invent_text(self):
        output = render_brief(inventory("Caption\f\f", "Example"), sample("page-image", page=2, lines=()))
        self.assertIn("Page 2", output)
        self.assertIn("No text was extracted", output)

    def test_editable_rebuild_requires_evidence(self):
        with self.assertRaisesRegex(ValueError, "requires extracted evidence lines"):
            render_brief(inventory("Caption", "Example"), sample(lines=()))

    def test_rejects_missing_page_line_or_duplicate_locator(self):
        document = inventory("Caption", "Example")
        for plan in [sample(page=2), sample(lines=(2,)), sample(lines=(1, 1))]:
            with self.subTest(plan=plan), self.assertRaises(ValueError):
                render_brief(document, plan)

    def test_keeps_cues_when_not_selected(self):
        document = inventory("Heading\nTable 1. Data\nFootnote 2: Scope", "Example")
        output = render_brief(document, sample())
        self.assertIn("Table · p. 1, line 2", output)
        self.assertIn("Note · p. 1, line 3", output)

    def test_rejects_non_sequential_page_metadata(self):
        document = inventory("Caption", "Example")
        document["pages"][0]["page"] = True
        with self.assertRaisesRegex(ValueError, "must identify page"):
            render_brief(document, sample())

    def test_fixture_cli(self):
        output = subprocess.check_output([
            sys.executable, "-B", str(MAPPING), str(EXAMPLES / "pickup-inventory.json"),
            str(EXAMPLES / "pickup-decisions.json"),
        ])
        self.assertEqual(output, (EXAMPLES / "pickup-slide-brief.md").read_bytes())


if __name__ == "__main__":
    unittest.main()
