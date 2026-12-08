"""One-sentence office joke entry.

The joke turns a popular meeting-reduction policy against itself:
protecting a meeting-free day becomes the reason for the longest
meeting of the week.
"""

import os

ENTRY = (
    "Our office adopted No-Meeting Fridays, so now we hold one "
    "eight-hour Thursday meeting to plan how to protect them."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
