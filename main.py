"""Write the fridge light's one line to /output/entry.txt."""

import os

LINE = (
    "I saw him at 3 a.m. eating the dog's boiled chicken, "
    "mumbling 'protein is protein'; at breakfast the dog gets "
    "blamed for stealing its own dinner."
)


def main() -> None:
    # Gate: one line, 1-160 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
