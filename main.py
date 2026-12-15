"""Write the one-spreadsheet-formula guide to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = """Month-end customer totals, no pivot table (Google Sheets)
Paste in D1:
=QUERY(A2:B,"select A,sum(B) where A<>'' group by A order by sum(B) desc label sum(B) ''",0)

Example (A Customer | B Amount -> D:E result):
Ana | 10
Ben | 5
Ana | 7
(blank) | 99
Ben | 3
-> Ana | 17
   Ben | 8

Use when: 5,000 order rows need totals per customer, biggest first, every month. One cell replaces building a pivot and dragging SUMIF down hundreds of rows; paste new orders under the old ones and the open A2:B range includes them, no refresh.

Error checklist:
- #REF!: clear the cells right of and below D1; the result needs room to spill.
- Totals too low, or SUM errors: amounts stored as text are skipped or break the sum — convert column B to real numbers, don't just left-align them.
- "Ana" and "Ana " listed twice: trailing spaces make separate groups; clean column A first.
- A "Customer" row in the output: you started at A1; keep the header out with A2:B."""


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
