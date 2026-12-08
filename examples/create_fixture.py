"""Generate the three-page synthetic input using optional ReportLab."""

import sys
from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas


def create_fixture(output):
    document = canvas.Canvas(str(output), pagesize=letter, invariant=True)
    document.setTitle("Synthetic library pickup pilot")
    document.setAuthor("Oria synthetic examples")

    def label(x, y, value, size=11, bold=False):
        document.setFillColor(HexColor("#14213d"))
        document.setFont("Helvetica-Bold" if bold else "Helvetica", size)
        document.drawString(x, y, value)

    label(72, 708, "Library pickup pilot", 26, True)
    label(72, 669, "Same-day pickups increased from 28 to 39 per week.")
    label(72, 649, "The pilot covered one branch over two weeks.")
    label(72, 608, "Table 1. Baseline 28; pilot 39.")
    label(72, 568, "Footnote 1: Counts exclude locker pickups.")
    document.showPage()

    document.showPage()

    label(72, 708, "Pickup-area floor plan", 26, True)
    document.setStrokeColor(HexColor("#3157b7"))
    document.setLineWidth(2)
    document.rect(72, 490, 180, 160)
    document.rect(275, 490, 215, 160)
    label(100, 565, "Entrance")
    label(305, 565, "Pickup shelf")
    label(72, 452, "Figure 1. entrance and pickup shelf layout.")
    label(72, 411, "Note: Diagram is schematic and not to scale.")
    document.showPage()
    document.save()


if __name__ == "__main__":
    create_fixture(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("pickup-pilot.pdf"))
