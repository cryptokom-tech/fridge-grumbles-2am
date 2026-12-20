#!/usr/bin/env python3
"""What the Fridge Grumbles at 2 AM (make.fun).

Writes one funny one-line complaint from a refrigerator at 2 AM
to /output/entry.txt.
"""
import os
import sys

LINE = (
    "For six years I have hummed the same note at 2 AM while you open "
    "me, sigh, and close me like I disappointed you."
)


def main() -> int:
    text = LINE.strip()
    if not 1 <= len(text) <= 139:
        print(f"entry must be 1-139 chars, got {len(text)}", file=sys.stderr)
        return 1
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    # Brief bans links and mentions: reject them outright so a bad line
    # fails loudly instead of silently passing the gate.
    for banned in ("http://", "https://", "www.", "@"):
        if banned in text:
            print(f"entry must not contain links or mentions ({banned})", file=sys.stderr)
            return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
