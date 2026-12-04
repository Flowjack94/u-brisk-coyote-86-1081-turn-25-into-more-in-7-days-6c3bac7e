#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line.

Writes a single 170-character plan to /output/entry.txt: an itemised
$25 window-cleaning kit, a $15-per-shop rate, 4 shops a day, $25 back by
Tuesday, $300 by Sunday, and a fallback (a no just means the next door).
Standard library only. No input files are read.
"""

import os

ENTRY = (
    "Monday: squeegee $10, bucket $5, soap $3, cloths $7. "
    "Wash storefront windows $15 each, 4 shops a day \u2014 "
    "$25 back by Tuesday, $300 by Sunday; "
    "a no just means the next door."
)


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    _ = input_dir  # No input files for this bounty; the plan is fixed.
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
