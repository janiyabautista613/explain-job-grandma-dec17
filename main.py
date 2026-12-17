# SPDX-License-Identifier: MIT
"""Write one sentence explaining a modern job to grandma."""

import os

LINE = (
    "Grandma, I'm a content moderator: I spend all day peeling rude "
    "sticky notes off the internet's fridge before your grandchildren read them."
)


def main() -> None:
    words = LINE.split()
    assert 1 <= len(words) <= 25, f"word count out of range: {len(words)}"
    assert 1 <= len(LINE) <= 200, f"character count out of range: {len(LINE)}"
    assert LINE.endswith(".") and LINE.count(".") == 1, "must be one sentence"

    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as entry:
        entry.write(LINE + "\n")


if __name__ == "__main__":
    main()
