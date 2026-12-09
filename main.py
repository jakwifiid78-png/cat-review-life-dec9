"""Your Cat's One-Line Review of Your Life Choices — make.fun entry."""

import os

LINE = "Day 400 of watching you work late for money you spend on my treats while calling your ex 'just a friend' — solid plan, if I had thumbs I'd intervene."


def main() -> None:
    # Exactly one line, no trailing newline in the output file.
    assert "\n" not in LINE and "\r" not in LINE
    assert 0 < len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
