---
name: pdf-page-inventory
description: Inventory page-separated PDF text with page and line references, blank-page notices, and figure, table or footnote cues. Use for reviewing PDF exports before creating slides.
---

# PDF page inventory

1. Use the supplied local UTF-8 export. For a local PDF with selectable text, run `pdftotext -layout input.pdf input.txt` if Poppler is installed. Preserve literal form feeds.
2. Run `python3 scripts/inventory_pages.py input.txt --document "Source label"` using the bundled script. Resolve the script relative to this skill and the input in the user's working folder.
3. Keep the page and line locators. A page with no extracted text needs visual inspection. Check figure, table and footnote cues against the original. [Export format](references/page-export.md)
4. When asked for exact stdout, return the command output verbatim.
