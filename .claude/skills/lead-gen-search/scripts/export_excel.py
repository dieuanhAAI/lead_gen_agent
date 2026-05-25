#!/usr/bin/env python3
"""Export lead gen JSON to Excel with fixed column order."""

from __future__ import annotations

import json
import sys
from pathlib import Path

try:
    from openpyxl import Workbook
    from openpyxl.styles import Font
    from openpyxl.utils import get_column_letter
except ImportError:
    print("Missing dependency: pip install openpyxl", file=sys.stderr)
    sys.exit(1)

COLUMNS = [
    "Company name",
    "Website",
    "Linkedin Company URL",
    "Company Headquater",
    "Region",
    "Company size",
    "Industry",
    "Funding round",
    "Funding amount",
    "Funding date",
    "Company description",
    "Use of funds",
    "Source url (for funding info)",
    "Hiring",
    "Have tech people in popular tech hub?",
]


def load_rows(path: Path) -> list[dict]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise ValueError("JSON root must be an array of company objects")
    return data


def export(rows: list[dict], out_path: Path) -> None:
    wb = Workbook()
    ws = wb.active
    ws.title = "Leads"

    header_font = Font(bold=True)
    for col_idx, header in enumerate(COLUMNS, start=1):
        cell = ws.cell(row=1, column=col_idx, value=header)
        cell.font = header_font

    for row_idx, row in enumerate(rows, start=2):
        if not isinstance(row, dict):
            raise ValueError(f"Row {row_idx - 1} is not an object")
        for col_idx, header in enumerate(COLUMNS, start=1):
            value = row.get(header, "")
            if value is None:
                value = ""
            ws.cell(row=row_idx, column=col_idx, value=str(value))

    for col_idx, header in enumerate(COLUMNS, start=1):
        letter = get_column_letter(col_idx)
        max_len = len(header)
        for row in ws.iter_rows(
            min_row=2, max_row=ws.max_row, min_col=col_idx, max_col=col_idx
        ):
            for cell in row:
                if cell.value:
                    max_len = max(max_len, min(len(str(cell.value)), 80))
        ws.column_dimensions[letter].width = min(max_len + 2, 60)

    ws.freeze_panes = "A2"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(out_path)


def main() -> None:
    if len(sys.argv) < 3:
        print(
            "Usage: python export_excel.py <input.json> <output.xlsx>",
            file=sys.stderr,
        )
        sys.exit(1)

    in_path = Path(sys.argv[1])
    out_path = Path(sys.argv[2])

    if not in_path.exists():
        print(f"Input not found: {in_path}", file=sys.stderr)
        sys.exit(1)

    rows = load_rows(in_path)
    if not rows:
        print("Warning: no rows in JSON", file=sys.stderr)

    export(rows, out_path)
    print(f"Wrote {len(rows)} rows to {out_path}")


if __name__ == "__main__":
    main()
