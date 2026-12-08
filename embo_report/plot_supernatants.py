"""Usage: python plot_supernatants.py INPUT.xlsx OUTPUT.pdf

Dependencies: openpyxl, reportlab. Use --arial to supply an Arial TTF.
"""

import argparse
import math
import os
from pathlib import Path

from openpyxl import load_workbook
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas


def read_points(path):
    workbook = load_workbook(path, read_only=True, data_only=True)
    try:
        rows = workbook["mass spectrometry_supernatants"].values
        header = next(rows)
        gene_index = header.index("Genes")
        fc_index = header.index("FC_HIV-1 vs mock")
        points = []
        skipped = 0
        for row in rows:
            gene, fc = row[gene_index], row[fc_index]
            if gene and isinstance(fc, (float, int)) and math.isfinite(fc) and fc > 0:
                points.append((str(gene).strip(), math.log2(fc)))
            else:
                skipped += 1
        return sorted(points, key=lambda point: point[1], reverse=True), skipped
    finally:
        workbook.close()


def draw_arrow(pdf, start, target):
    angle = math.atan2(target[1] - start[1], target[0] - start[0])
    tip_x = target[0] - 2 * math.cos(angle)
    tip_y = target[1] - 2 * math.sin(angle)
    pdf.line(*start, tip_x, tip_y)
    head = pdf.beginPath()
    head.moveTo(tip_x, tip_y)
    for offset in (-0.42, 0.42):
        head.lineTo(tip_x - 4 * math.cos(angle + offset),
                    tip_y - 4 * math.sin(angle + offset))
    head.close()
    pdf.drawPath(head, fill=1, stroke=0)


def plot(points, output, arial):
    pdfmetrics.registerFont(TTFont("Arial", str(arial)))
    pdf = Canvas(str(output), pagesize=(324, 228), initialFontName="Arial")
    pdf.setTitle("Mass spectrometry of supernatants")
    left, right, bottom, top = 47, 312, 34, 216
    low = math.floor(min(value for _, value in points))
    high = math.ceil(max(value for _, value in points)) + 0.18

    def x(rank):
        return left + (right - left) * rank / (len(points) + 1)

    def y(value):
        return bottom + (top - bottom) * (value - low) / (high - low)

    pdf.setStrokeColor("#747474")
    pdf.setLineWidth(0.65)
    pdf.setDash(3, 2)
    pdf.line(left, y(math.log2(1.3)), right, y(math.log2(1.3)))
    pdf.setDash()
    pdf.setFillColor("#222222")
    for rank, (_, value) in enumerate(points, 1):
        pdf.circle(x(rank), y(value), 0.48, stroke=0, fill=1)

    pdf.setStrokeColor("#222222")
    pdf.setLineWidth(0.75)
    pdf.lines([(left, bottom, right, bottom), (left, bottom, left, top)])
    pdf.setFont("Arial", 8)
    for value in range(low, math.floor(high) + 1):
        pdf.line(left - 3, y(value), left, y(value))
        pdf.drawRightString(left - 6, y(value) - 2.7, str(value))
    for rank in range(0, len(points) + 1, 500):
        pdf.line(x(rank), bottom, x(rank), bottom - 3)
        pdf.drawCentredString(x(rank), bottom - 13, str(rank))
    pdf.drawCentredString((left + right) / 2, 8, "Gene rank")
    pdf.saveState()
    pdf.translate(13, (bottom + top) / 2)
    pdf.rotate(90)
    pdf.drawCentredString(0, 0, "log2(FC HIV-1 vs mock)")
    pdf.restoreState()

    labels = {
        "YBX1": ("YBX1", 25, 45),
        "ZC3HAV1": ("ZAP", 43, 30),
        "NSUN2": ("NSUN2", 57, 17),
        "DDX17": ("DDX17", 48, 24),
    }
    pdf.setFont("Arial", 6)
    pdf.setLineWidth(0.55)
    found = set()
    for rank, (gene, value) in enumerate(points, 1):
        if gene not in labels:
            continue
        found.add(gene)
        label, dx, dy = labels[gene]
        px, py = x(rank), y(value)
        pdf.setFillColor("#B22222")
        pdf.circle(px, py, 1.65, stroke=0, fill=1)
        pdf.setFillColor("#222222")
        draw_arrow(pdf, (px + dx - 2, py + dy + 1), (px, py))
        pdf.drawString(px + dx, py + dy, label)
    if missing := labels.keys() - found:
        raise ValueError(f"Missing target genes: {sorted(missing)}")
    pdf.save()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--arial", type=Path,
                        default=Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts/arial.ttf")
    args = parser.parse_args()
    points, skipped = read_points(args.input)
    plot(points, args.output, args.arial)
    print(f"Plotted {len(points)} rows and skipped {skipped} rows.")

