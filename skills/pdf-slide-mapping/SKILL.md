---
name: pdf-slide-mapping
description: Turn reviewed PDF page evidence into a PowerPoint slide brief, choosing editable rebuild or page image while retaining page, figure and footnote references.
---

# PDF slide mapping

1. Use a page inventory and a reviewed slide decision file. Each decision names its source page, title, mode, reason and relevant evidence lines. [Decision format](references/mapping.md)
2. Choose `editable-rebuild` for content that must stay editable and has reviewed extracted evidence. Choose `page-image` to keep visual arrangements from an original page. Review the original page for both modes.
3. Run `python3 scripts/map_slides.py inventory.json decisions.json` using the bundled script. Resolve the script relative to this skill and the inputs in the user's working folder.
4. When asked for exact stdout, return the command output verbatim.
