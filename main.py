"""One-line office joke for the make.fun Laugh-Off.

Writes a single joke about office life to /output/entry.txt.
Gate: UTF-8 text of 1 to 200 characters, not only white space.
"""

import os
import sys

LINE = (
    "Someone labelled my lunch 'DO NOT TOUCH' in the office fridge, "
    "so I labelled theirs 'PROPERTY OF THE COMPANY' and watched Legal take it."
)


def main() -> int:
    text = LINE.strip()
    if not (1 <= len(text) <= 200) or not text.strip():
        print(f"gate check failed: {len(text)} characters", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print("gate check failed: read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote /output/entry.txt ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
