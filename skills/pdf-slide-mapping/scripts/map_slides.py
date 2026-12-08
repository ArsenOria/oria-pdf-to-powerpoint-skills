"""Map reviewed PDF pages and retained evidence to a slide brief."""

import argparse
import json
import re
import sys
from pathlib import Path


MODES = {
    "editable-rebuild": "Rebuild as editable slide elements. Compare the result with the original page.",
    "page-image": "Use the original page as a picture. Confirm legibility and any labels before presenting.",
}


def unique_fields(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def read_object(path):
    value = json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_fields)
    if not isinstance(value, dict):
        raise ValueError(f"{path.name} must contain a JSON object")
    return value


def single_line(value, label):
    if not isinstance(value, str) or not value.strip() or len(value.splitlines()) != 1:
        raise ValueError(f"{label} must be a nonempty single line")
    return value.strip()


def md(value):
    return re.sub(r"([\\`*_{}\[\]<>|])", r"\\\1", value)


def index_pages(data):
    pages = data.get("pages")
    if not isinstance(pages, list) or not pages or type(data.get("page_count")) is not int or data["page_count"] != len(pages):
        raise ValueError("inventory must contain exactly page_count pages")
    result = {}
    for page, record in enumerate(pages, 1):
        if not isinstance(record, dict) or type(record.get("page")) is not int or record["page"] != page:
            raise ValueError(f"inventory row {page} must identify page {page}")
        rows = record.get("lines")
        if not isinstance(rows, list) or record.get("text_available") is not bool(rows):
            raise ValueError(f"page {page} has inconsistent text availability")
        lines = {}
        previous = 0
        for row in rows:
            if not isinstance(row, dict) or type(row.get("line")) is not int or row["line"] <= previous:
                raise ValueError(f"page {page} line numbers must increase")
            text = single_line(row.get("text"), f"page {page} line text")
            cue = row.get("cue")
            if cue not in (None, "figure", "table", "note"):
                raise ValueError(f"page {page} contains an invalid cue")
            previous = row["line"]
            lines[previous] = (text, cue)
        result[page] = lines
    return result


def render_brief(data, plan):
    label = single_line(data.get("document"), "document")
    title = single_line(plan.get("title"), "title")
    pages = index_pages(data)
    slides = plan.get("slides")
    if not isinstance(slides, list) or not slides:
        raise ValueError("slides must contain at least one decision")

    output = [f"# {md(title)}", "", f"Source document · {md(label)}"]
    for number, slide in enumerate(slides, 1):
        if not isinstance(slide, dict):
            raise ValueError(f"slide {number} must be an object")
        page = slide.get("page")
        if type(page) is not int or page not in pages:
            raise ValueError(f"slide {number} must cite an existing page")
        mode = slide.get("mode")
        if not isinstance(mode, str) or mode not in MODES:
            raise ValueError(f"slide {number} must use editable-rebuild or page-image")
        slide_title = single_line(slide.get("title"), f"slide {number} title")
        reason = single_line(slide.get("reason"), f"slide {number} reason")
        lines = pages[page]
        selected = slide.get("evidence_lines", [])
        if not isinstance(selected, list) or any(type(line) is not int or line not in lines for line in selected):
            raise ValueError(f"slide {number} evidence lines must exist on page {page}")
        if len(set(selected)) != len(selected):
            raise ValueError(f"slide {number} repeats an evidence line")
        if mode == "editable-rebuild" and not selected:
            raise ValueError(f"slide {number} editable rebuild requires extracted evidence lines")

        output.extend([
            "", f"## {number}. {md(slide_title)}", "",
            f"- Source · Page {page}",
            f"- Mode · {mode}",
            f"- Reason · {md(reason)}",
            f"- Next step · {MODES[mode]}",
        ])
        if not lines:
            output.append("- Review · No text was extracted. Inspect the visual page before use.")
        if selected:
            output.extend(["", "Source excerpts"])
            for line in sorted(selected):
                text, _ = lines[line]
                output.append(f"- p. {page}, line {line} · {md(text)}")
        cues = [(line, text, cue) for line, (text, cue) in lines.items() if cue is not None]
        if cues:
            output.extend(["", "Figures, tables and notes to retain"])
            for line, text, cue in cues:
                output.append(f"- {cue.capitalize()} · p. {page}, line {line} · {md(text)}")
    return "\n".join(output) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inventory", type=Path)
    parser.add_argument("decisions", type=Path)
    args = parser.parse_args()
    try:
        output = render_brief(read_object(args.inventory), read_object(args.decisions))
    except (OSError, ValueError) as error:
        parser.exit(2, f"Error: {error}\n")
    sys.stdout.write(output)


if __name__ == "__main__":
    main()
