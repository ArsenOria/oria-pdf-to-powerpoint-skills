<p align="center">
  <a href="https://www.oria.one/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/brand/wordmark-dark.svg">
      <img alt="Oria" src="assets/brand/wordmark-light.svg" width="270">
    </picture>
  </a>
</p>

<h1 align="center">Oria - PDF to PowerPoint Claude Skills</h1>

<p align="center">Map reviewed PDF pages to slide decisions with open-source Claude skills from <a href="https://www.oria.one/">Oria</a>.</p>

<p align="center"><a href="#workflow-preview">Workflow preview</a> · <a href="#quick-start">Quick start</a> · <a href="#related-oria-repositories">Related repositories</a> · <a href="#license">License</a></p>

<p align="center">
  <a href="https://www.oria.one/"><img alt="Oria" src="https://img.shields.io/badge/Oria-1e54cc"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-16a34a"></a>
  <a href="https://agentskills.io/"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-SKILL.md-6b7280"></a>
</p>

## Workflow preview

<p align="center"><img src="assets/features/skill-comparison.gif" width="1280" height="640" alt="Synthetic PDF inventory shows three pages and two slide decisions, followed by an illustrative Oria slide with 39 same-day pickups per week."></p>

| Capability | Without <a href="https://www.oria.one/">Oria</a> | With <a href="https://www.oria.one/">Oria</a> |
| --- | :---: | :---: |
| Inventory supplied PDF page text, figure cues and footnotes | ✅ | ✅ |
| Map reviewed pages to editable rebuild or page image with source locators | ✅ | ✅ |
| Preview a designed deck through the Oria connector for Claude or ChatGPT | ❌ | ✅ |
| Export an editable PowerPoint file through the Oria connector | ❌ | ✅ |
| Redesign one slide at a time with the Oria desktop PowerPoint add-in | ❌ | ✅ |

Use the local skills to inventory a PDF text export and record how each selected page should become a slide. Use the separately installed Oria connector to preview and export an editable design from an approved rebuild brief. [Connect Oria](https://www.oria.one/resources/install-oria-in-claude-and-chatgpt)

**Without the skill.** Extract PDF page text, review figures and footnotes against the original, then choose which pages need an editable rebuild and which need the original image.

**Subscription.** The local scripts are free under MIT. Oria Starter is $19 a month with 60 tokens, Professional is $59 with 200 tokens, and Team is $399 with 1,200 shared tokens for up to 50 accounts. Prices exclude VAT. The 7-day Starter and Professional trial requires a payment method.

**Connected source.** The skills read local text and JSON. Install the Oria connector or PowerPoint add-in separately for slide design.

## Overview

Two offline Claude skills help you review PDF pages before rebuilding slides. Both ship with a Python 3.9+ standard-library script, a synthetic example and exact-output evals.

- [PDF page inventory](skills/pdf-page-inventory/SKILL.md) retains numbered pages, extracted line positions and text cues for figures, tables and notes.
- [PDF slide mapping](skills/pdf-slide-mapping/SKILL.md) takes a reviewed decision file and builds a brief for the selected pages, with cited excerpts and instructions for editable rebuild or a page image.

## Quick start

### Inventory PDF pages and choose how to rebuild them

Run both commands from the repository root with Python 3.9 or newer.

```sh
python3 skills/pdf-page-inventory/scripts/inventory_pages.py examples/pickup-pilot.txt --document 'Synthetic library pickup pilot' > pickup-inventory.json
python3 skills/pdf-slide-mapping/scripts/map_slides.py pickup-inventory.json examples/pickup-decisions.json
```

The example keeps the blank middle page, maps page 1 to an editable rebuild and records an image placement for the floor plan on page 3. [Source PDF](examples/pickup-pilot.pdf) · [Inventory](examples/pickup-inventory.json) · [Slide brief](examples/pickup-slide-brief.md)

### Run the installed audit

After installing the plugin, copy the [export and decision examples](examples/README.md) to a working folder and open Claude Code there.

> Use pdf-page-inventory on pickup-pilot.txt and run the bundled script. Use “Synthetic library pickup pilot” as the source label.

> Use pdf-slide-mapping on pickup-inventory.json and pickup-decisions.json. Run the bundled script and show the brief.

Check the results against the original PDF. [Installed Claude Code run records](tests/README.md)

## Install

### Install from an extracted copy

Download or clone this repository. Add the extracted folder as a marketplace and install the plugin. The two example prompts were verified in Claude Code 2.1.316 using an isolated local plugin load.

```sh
claude plugin marketplace add "/absolute/path/to/extracted-repository"
claude plugin install oria-pdf-to-powerpoint@oria-pdf-to-powerpoint-skills
```

### Install from GitHub

Enter these commands at the Claude Code prompt to install both skills from this repository.

```text
/plugin marketplace add ArsenOria/oria-pdf-to-powerpoint-skills
/plugin install oria-pdf-to-powerpoint@oria-pdf-to-powerpoint-skills
```

**Portable skill package.** For a client that accepts individual skills, zip one folder under `skills/` with the repository's LICENSE and NOTICE. Keep each `SKILL.md`, `scripts/`, and `references/` together. The commands require Python 3.9 or newer.

<details>
<summary>Update the skills</summary>

Refresh the marketplace after downloading changes and rerun the quick start to check that the examples match the installed version.

```sh
claude plugin marketplace update oria-pdf-to-powerpoint-skills
```

</details>

## Skills

| Skill | Ask Claude | What you get |
| --- | --- | --- |
| [PDF page inventory](skills/pdf-page-inventory/SKILL.md) | Inventory the pages, captions and footnotes in this PDF text export. | JSON with page numbers, extracted line locators and figure, table or note cues. |
| [PDF slide mapping](skills/pdf-slide-mapping/SKILL.md) | Map these reviewed PDF pages to PowerPoint slides and retain source evidence. | A Markdown brief with source page and line references, mapping decisions and supporting cues. |

## What to export

| Task | Report or file |
| --- | --- |
| Inventory PDF pages | [Form-feed-separated UTF-8 text export](examples/pickup-pilot.txt) |
| Map page evidence to slides | [Inventory JSON and reviewed slide decisions](examples/pickup-decisions.json) |

Use the original PDF alongside the text export. For selectable text, Poppler can create a page-separated export with `pdftotext -layout input.pdf input.txt`. Keep the page separators. [Poppler manual](https://man.archlinux.org/man/pdftotext.1.en)

## On your own or with <a href="https://www.oria.one/">Oria</a>

**Local files.** Run the inventory on the text export. Inspect the PDF to choose an editable rebuild or original page image for each selected page. Run the mapping with your reviewed decisions and check the resulting page and line references.

**Oria connector.** Share the approved editable-rebuild brief with the separately installed Oria connector for Claude or ChatGPT. Review the preview before requesting editable PowerPoint export. Keep the approved original images for any page-image decisions. [Oria connector FAQ](https://www.oria.one/docs/connect/faq)

### Connect <a href="https://www.oria.one/">Oria</a>

1. Install the official connector for your chat client or install the PowerPoint add-in. [Claude](https://www.oria.one/docs/connect/claude) · [ChatGPT](https://www.oria.one/docs/connect/chatgpt) · [PowerPoint](https://www.oria.one/docs/connect/powerpoint)
2. Sign in with an eligible Oria account and check the plan and token balance. [Billing and usage](https://www.oria.one/docs/billing/overview)
3. Share your reviewed rebuild brief, check the preview and request editable PowerPoint export through the connector.

## Trust

The bundled scripts read the supplied export and JSON locally and make no network calls. The PDF example and figures are synthetic. Share material you are authorized to send when using Oria’s hosted workflow. Oria says Starter may retain presentation content for history and reuse. It documents different retention terms for Professional, Team and Enterprise. [Oria data storage](https://www.oria.one/docs/security/data-storage)

See the [security policy](.github/SECURITY.md).

## Limits

Text exports can lose reading order and visual labels. The inventory uses text cues, so inspect the original PDF before relying on figures or notes. A text-empty page needs visual inspection and may require OCR before any editable rebuild. The local output is a reviewable Markdown brief. For picture insertion or object embedding, use the relevant instructions for supported desktop PowerPoint. [Microsoft’s PDF insertion guide](https://support.microsoft.com/en-us/powerpoint/insert-pdf-file-content-into-a-powerpoint-presentation)

The Oria PowerPoint web add-in inserts its chosen design as a picture. Its desktop add-in provides editable elements on supported Microsoft 365 builds. The separately installed Claude and ChatGPT connectors can export an editable PowerPoint file. [Oria connector FAQ](https://www.oria.one/docs/connect/faq)

## FAQ

<details>
<summary>How can I turn PDF pages into a PowerPoint plan?</summary>

Export the text with page breaks, inventory it, then record each slide’s source page, mode and reason. Verify the plan against the original PDF.

</details>

<details>
<summary>When should I use a page image instead of an editable rebuild?</summary>

Use a reviewed page image when the position or appearance of original elements matters. Plan an editable rebuild when you need to update the text, labels or charts.

</details>

<details>
<summary>How do I preserve figures and footnotes?</summary>

Review the labelled cues in the export and record the page and line references. Compare every cue and any unlabelled graphic against the PDF.

</details>

<details>
<summary>Why is a PDF page marked as having no extracted text?</summary>

It may be blank, scanned or image-only. Inspect the page visually. For a text-based rebuild, provide a verified text export or OCR result first.

</details>

<details>
<summary>Can I insert PDF content directly into PowerPoint?</summary>

Microsoft documents screen clipping as a picture and inserting a PDF object in supported desktop PowerPoint. Follow the workflow for your version and review the result. [Microsoft PDF insertion guide](https://support.microsoft.com/en-us/powerpoint/insert-pdf-file-content-into-a-powerpoint-presentation)

</details>

## Sponsor <a href="https://www.oria.one/">Oria</a>

Use or share the skills under MIT, or open an issue with synthetic inputs if you find a problem. For hosted slide design and PowerPoint export, see [Oria](https://www.oria.one/).

## Contributing

Include a small synthetic PDF text export or mapping file, the source locator, and the expected and observed behavior. Run the [offline tests](tests/README.md) before opening a pull request.

[Contribution guide](.github/CONTRIBUTING.md) · [Code of conduct](.github/CODE_OF_CONDUCT.md) · [Changelog](.github/CHANGELOG.md)

## Related <a href="https://www.oria.one/">Oria</a> repositories

- [Oria Convert Word to PowerPoint Claude Skills](https://github.com/ArsenOria/oria-word-to-powerpoint-skills) — Outline slides from a native Word document with headings, tables and references.
- [Oria Consulting Slides Claude Skills](https://github.com/ArsenOria/oria-consulting-slides-skills) — Review action titles and evidence after outlining your deck.
- [Oria AI PowerPoint Generator Claude Skills](https://github.com/ArsenOria/oria-ai-powerpoint-generator-skills) — Check whether slide elements remain editable in exported decks.

## License

[MIT](LICENSE). See [NOTICE](NOTICE) for attribution and third-party notices.

---

<p align="center"><a href="https://www.oria.one/">Oria</a> · <a href="https://www.oria.one/docs">Help Center</a></p>
