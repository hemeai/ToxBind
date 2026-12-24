"""Export the reviewed outcomes to a filterable Excel workbook with openpyxl."""

import csv
from pathlib import Path
from textwrap import wrap

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent
WIDTHS = (22, 11, 23, 22, 28, 36, 39, 41, 24, 35)
NAVY = "123047"
TEAL = "076965"


def read_rows():
    """Reject incomplete entries or unsafe cell types before replacing an export."""
    with (ROOT / "outcomes.csv").open(encoding="utf-8", newline="") as source:
        rows = list(csv.reader(source, strict=True))
    if len(rows) < 2 or rows[0][-1] != "Source URL":
        raise ValueError("Expected a header and evidence rows")
    for index, row in enumerate(rows, 1):
        if len(row) != len(WIDTHS) or any(not cell.strip() or cell.startswith("=") for cell in row):
            raise ValueError(f"Invalid fields in row {index}")
        if index > 1:
            if not row[-1].startswith("https://"):
                raise ValueError(f"Missing source in row {index}")
            row[1] = int(row[1])
    return rows


def export():
    """Keep one row per finding and verify the saved workbook against the CSV."""
    rows = read_rows()
    book = Workbook()
    sheet = book.active
    sheet.title = "Evidence"
    sheet.sheet_view.showGridLines = False
    sheet.sheet_view.zoomScale = 85
    sheet.sheet_properties.pageSetUpPr.fitToPage = True
    sheet.page_setup.orientation = "landscape"
    sheet.page_setup.paperSize = sheet.PAPERSIZE_A3
    sheet.page_setup.fitToWidth = 1
    sheet.page_setup.fitToHeight = 0
    sheet.print_title_rows = "1:3"
    sheet.freeze_panes = "C4"
    sheet.sheet_properties.tabColor = TEAL
    for col, width in enumerate(WIDTHS, 1):
        sheet.column_dimensions[get_column_letter(col)].width = width
    for row, title, color, size in [
        (1, "ToxBind    /    Snakebite evidence", NAVY, 16),
        (2, "Each row is one finding. Repeated studies share data. Click a study name to open its source. Filter Source detail for abstract-only entries.", TEAL, 11),
    ]:
        sheet.merge_cells(start_row=row, end_row=row, start_column=1, end_column=10)
        cell = sheet.cell(row, 1, title)
        cell.font = Font(name="Arial", size=size, bold=row == 1, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor=color)
        cell.alignment = Alignment(vertical="center", indent=1)
        sheet.row_dimensions[row].height = 34 if row == 1 else 26
    for index, row in enumerate(rows, 3):
        lines = 1
        for col, value in enumerate(row, 1):
            cell = sheet.cell(index, col, value)
            linked = index > 3 and col in (1, 10)
            if linked:
                cell.hyperlink = row[-1]
            fill = "EDF5F6" if index % 2 == 0 else "FFFFFF"
            if value == "Abstract only":
                fill = "FFE9BA"
            cell.fill = PatternFill("solid", fgColor=NAVY if index == 3 else fill)
            cell.font = Font(name="Arial", size=10, bold=index == 3 or col == 1,
                             color="FFFFFF" if index == 3 else TEAL if linked else NAVY,
                             underline="single" if linked else None)
            cell.alignment = Alignment(vertical="center", wrap_text=True, horizontal="left")
            lines = max(lines, len(wrap(str(value), int(WIDTHS[col - 1] * 0.8))))
        sheet.row_dimensions[index].height = 33 if index == 3 else 16 * lines + 14
    sheet.auto_filter.ref = f"A3:J{sheet.max_row}"
    output = ROOT / "outcomes.xlsx"
    book.save(output)
    check = load_workbook(output).active
    if list(check.iter_rows(min_row=3, values_only=True)) != list(map(tuple, rows)):
        raise ValueError("Workbook contents differ from the CSV")
    for index, row in enumerate(rows[1:], 4):
        if any(check.cell(index, col).hyperlink.target != row[-1] for col in (1, 10)):
            raise ValueError(f"Incorrect source link in workbook row {index}")
    print(f"Verified {len(rows)-1} findings in {output.name}")


if __name__ == "__main__":
    export()
