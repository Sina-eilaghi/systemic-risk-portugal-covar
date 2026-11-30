"""Build the tidy input file the notebooks read, from the raw Bloomberg export.

The raw export has several header rows and one block of three columns per bank
(PX_LAST, BS_TOT_ASSET, PX_TO_BOOK_RATIO). The output has one 'Dates' column and
columns named <TICKER>_<FIELD>, newest date first. The raw file is not changed.

Market data is not included in this repository. Run from the project folder:

    python prepare_data.py
"""
import datetime
from pathlib import Path

import numpy as np
import openpyxl
import pandas as pd

DATA = Path(__file__).resolve().parent / "data_raw"
SOURCE = DATA / "bloomberg_international_banks_raw.xlsx"
TARGET = DATA / "bloomberg_international_banks_clean.xlsx"
SHEET = "Sheet3"
FIELDS = ("PX_LAST", "BS_TOT_ASSET", "PX_TO_BOOK_RATIO")


def bank_name(bloomberg_ticker):
    """'NDA FH Equity' -> 'NDA', '8601 JT Equity' -> 'JT_8601'."""
    code, market = bloomberg_ticker.split()[:2]
    return f"{market}_{code}" if code.isdigit() else code


def main():
    sheet = openpyxl.load_workbook(SOURCE, read_only=True, data_only=True)[SHEET]
    rows = list(sheet.iter_rows(values_only=True))

    header_row = next(i for i, row in enumerate(rows) if row and row[0] == "Dates")
    ticker_row = next(row for row in rows[:header_row] if len(row) > 1 and str(row[1]).endswith("Equity"))
    data = [row for row in rows[header_row + 1:] if row and isinstance(row[0], datetime.datetime)]

    columns = {}
    for start, ticker in enumerate(ticker_row):
        if not ticker:
            continue
        name = bank_name(ticker)
        if f"{name}_{FIELDS[0]}" in columns:
            print(f"skipping second block for {name}")
            continue
        found = tuple(rows[header_row][start:start + 3])
        if found != FIELDS:
            raise ValueError(f"unexpected fields for {ticker}: {found}")
        for offset, field in enumerate(FIELDS):
            values = [row[start + offset] for row in data]
            # Bloomberg writes text such as '#N/A N/A' where there is no value
            columns[f"{name}_{field}"] = [v if isinstance(v, (int, float)) else np.nan for v in values]

    table = pd.DataFrame(columns, index=pd.Index([row[0] for row in data], name="Dates"))

    # Without any price-to-book value no market value of assets can be computed. This
    # removes the old VX listings of Credit Suisse and UBS (the SW listings remain).
    for column in [c for c in table.columns if c.endswith("_PX_TO_BOOK_RATIO")]:
        if table[column].isna().all():
            name = column[:-len("_PX_TO_BOOK_RATIO")]
            print(f"skipping {name}: no price-to-book data")
            table = table.drop(columns=[f"{name}_{field}" for field in FIELDS])
    table = table.sort_index(ascending=False)
    table.to_excel(TARGET, sheet_name=SHEET)
    print(f"{TARGET.name}: {table.shape[0]} dates, {table.shape[1] // 3} banks, "
          f"{table.index.min():%Y-%m-%d} to {table.index.max():%Y-%m-%d}")


if __name__ == "__main__":
    main()
