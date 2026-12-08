# Synthetic library pickup example

[The PDF](pickup-pilot.pdf) has a pickup-count page, a blank middle page and a schematic floor plan. The [text export](pickup-pilot.txt) was produced with `pdftotext -layout`. It retains the page breaks. The source figures and location are fictional.

The [inventory](pickup-inventory.json) keeps table and footnote lines on page 1, records that page 2 has no extracted text, and locates the diagram caption and scale note on page 3. The [decision file](pickup-decisions.json) selects an editable rebuild for page 1 and a page image for page 3. See the [resulting slide brief](pickup-slide-brief.md).

To regenerate the fixture, run `python3 examples/create_fixture.py` with ReportLab installed, then run `pdftotext -layout examples/pickup-pilot.pdf examples/pickup-pilot.txt`. The two bundled scripts work with the checked-in text and JSON on Python 3.9 without ReportLab or Poppler.
