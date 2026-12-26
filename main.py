"""Write the houseplant's one-sentence excuse to the entry file."""

import os

LINE = (
    'Your neighbor watered the plastic plant twice, told me through the '
    'window I was "looking dry," and left — so yes, I died in the good '
    "light where you'd have to notice."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
