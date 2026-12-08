"""Inventory page-separated PDF text with stable page and line locators."""

import argparse
import json
import re
import sys
from pathlib import Path


CUE_PATTERNS = {
    "figure": re.compile(r"^(?:figure|fig\.)\s+\d+\b", re.IGNORECASE),
    "table": re.compile(r"^table\s+\d+\b", re.IGNORECASE),
    "note": re.compile(r"^(?:footnote\b|(?:source|note)\s*:|\[\d+\])", re.IGNORECASE),
}


def inventory(text, document):
    chunks = text.split("\f")
    if len(chunks) > 1 and chunks[-1] == "":
        chunks.pop()
    pages = []
    for number, chunk in enumerate(chunks, 1):
        lines = []
        for line, raw in enumerate(chunk.splitlines(), 1):
            value = raw.strip()
            if value:
                cue = next((name for name, pattern in CUE_PATTERNS.items() if pattern.match(value)), None)
                lines.append({"line": line, "text": value, "cue": cue})
        pages.append({
            "page": number,
            "heading": lines[0]["text"] if lines else None,
            "text_available": bool(lines),
            "lines": lines,
        })
    return {"document": document, "page_count": len(pages), "pages": pages}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("export", type=Path, help="Local UTF-8 export with literal form feeds between pages")
    parser.add_argument("--document", required=True, help="Source document label")
    args = parser.parse_args()
    if not args.document.strip() or len(args.document.splitlines()) != 1:
        parser.error("--document must be a nonempty one-line label")
    try:
        text = args.export.read_text(encoding="utf-8-sig")
    except (OSError, ValueError) as error:
        parser.exit(2, f"Error: {error}\n")
    sys.stdout.write(json.dumps(inventory(text, args.document.strip()), indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
