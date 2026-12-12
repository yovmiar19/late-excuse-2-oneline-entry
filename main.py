"""Funniest One-Line Excuse for Being Late entry."""

import os

LINE = (
    "Sorry I'm late: I was ready at eight, but my reflection needed "
    "a second opinion, then a third, then legal counsel."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
