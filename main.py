"""Fifth snooze entry, revised after team review.

The brief asked for a specific detail over a generic wake-up
joke, so the clock now reports on the support group formed by
the boss, the cold floor and the 8:40 train.
"""

import os

LINE = (
    "Fifth snooze. Bold. Your boss, your cold floor and your 8:40 "
    "train have formed a support group, and they are all waiting "
    "downstairs."
)


def main() -> None:
    line = LINE.strip()
    assert line == LINE and "\n" not in line and "  " not in line
    assert len(line) <= 139, len(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
