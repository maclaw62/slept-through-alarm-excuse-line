"""Sleeping through the alarm: I heard it, agreed with it, and
voted to adjourn the morning until further notice.
"""

import os

LINE = (
    "I didn't sleep through the alarm; I heard it, agreed with it, "
    "and voted to adjourn until further notice."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        entry_path = os.path.join(output_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    print(LINE)  # one short line, as muttered half asleep at noon


if __name__ == "__main__":
    main()
