"""Fridge Light at 3 A.M. -- one line spoken by the fridge light.

Writes the entry line to entry.txt in the output directory. The output
directory is MAKEFUN_OUTPUT_DIR when that variable is set, and /output
otherwise, matching the program/v1 harness contract for this bounty.
"""

import os

ENTRY = (
    "3 a.m. I lit you eating Mom's tuna casserole, mumbling "
    "'just evening it out.' You'll blame your brother at breakfast: "
    "fair, he evened the other corner at 2."
)


def main() -> None:
    # The gate accepts 1 to 160 characters of UTF-8 text, on one line.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} characters"
    assert ENTRY.strip() and "\n" not in ENTRY, "entry must be one line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
