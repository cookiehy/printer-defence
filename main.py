"""The Printer's Defence: one line, in the printer's own voice."""

import os

LINE = (
    "In my defence, you ignore me for months, then expect perfection "
    "at 8:59. Even I need a warm-up page."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
