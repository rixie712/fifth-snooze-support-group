"""Fifth snooze entry, first draft after team review.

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
    assert "\n" not in LINE and len(LINE) <= 139, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
