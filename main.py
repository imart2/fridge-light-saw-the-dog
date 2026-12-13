"""Write the fridge light's one line to /output/entry.txt."""

import os

LINE = (
    "I saw him at 3 a.m. eating the dog's boiled chicken, "
    "mumbling 'protein is protein'; at breakfast the dog gets "
    "blamed for stealing its own dinner."
)


def main() -> None:
    # Gate: one line, 1-160 characters (this line is 145).
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 160, f"entry is {len(LINE)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
