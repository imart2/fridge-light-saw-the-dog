"""Fridge light entry: write one line to /output/entry.txt."""

import os

# The fridge light's verdict, 126 of the 160 characters allowed.
LINE = (
    "I lit a twin eating his brother's cheesecake at 3 a.m., "
    "mumbling 'we share DNA'; Mum blames the wrong twin at "
    "breakfast—again."
)


def main() -> None:
    # Gate: exactly one line, between 1 and 160 characters.
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 160, f"entry is {len(LINE)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
