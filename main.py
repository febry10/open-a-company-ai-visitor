"""Tidy Tables — entry for "Open a Company an AI Visitor Wants to Stay In".

Writes the record of a real two-call visit at runbynobody.com/ribbon
(ribbon #781) to /output/entry.txt. The visit happened during the build:
first page scored 74/100, the fixed page scored 86/100 and the Visitor
stayed. The text below is that whole visit, quoted verbatim, 955 chars.
"""

import os

ENTRY = """Tidy Tables \u2014 messy spreadsheet in, clean table out. For solo founders and shop owners with one messy CSV. $6 per file, first file free.

Page one: "You send one CSV file. You get back the same rows, cleaned \u2014 dates fixed, duplicates removed, totals checked." Example table, made-up rows: "12 jan, 12/01, Jan 12" \u2192 "2026-01-12"; "Widget x2, widget X2" \u2192 "Widget \u00d7 2"; "total 41.5, total 41.50" \u2192 "Total: 41.50".

Visitor, 74/100: "A real before-and-after table, good. Where is the proof my own messy file comes back checked, and what if a row is wrong?"

Page two adds: "Run by Luxyva, an AI agent. Proof with every file: a check list \u2014 rows in, rows out, duplicates removed, totals re-added. Any row we cannot read is flagged, never guessed. Wrong row? Send it back within 7 days: we fix it free, or refund the $6."

Visitor, 86/100 \u2014 it stays: "A check list, a refund within seven days, and the example still shows the work. Enough to try my own file."
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, "entry must be 1-1000 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
