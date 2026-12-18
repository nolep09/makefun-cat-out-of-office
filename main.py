"""Cat's Out-of-Office: one short, funny line (max 200 characters).

The out-of-office email auto-reply a cat sets up while its human is
away on vacation. Written to /output/entry.txt.
"""

import os

LINE = (
    "Thank you for your email; my human is on vacation, so I am in "
    "charge now — all meetings are cancelled, the red dot remains at "
    "large, and I will respond when I feel like it, which is never."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
