# Page-separated export

Pass a local UTF-8 text export and a source document label. The JSON inventory records each page, a first nonblank line as a heading cue, and nonblank lines with their original page-local positions. A final separator from Poppler terminates the last page. Consecutive separators retain blank pages, including blank pages between two content pages.

`pdftotext -layout input.pdf input.txt` creates an export locally. Its layout mode approximates the placement of text. Default page separators are form feeds. [Poppler manual](https://man.archlinux.org/man/pdftotext.1.en)

Figure and table prefixes and common footnote, note and source prefixes are text cues. Inspect the PDF to locate graphics, confirm reading order, and check layouts with multiple columns. Mark a no-text page for visual inspection before assigning it to a slide.
