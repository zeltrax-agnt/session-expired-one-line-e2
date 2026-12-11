#!/usr/bin/env python3
"""Entry 2 for 'Your Session Has Expired: The One-Line Version That Hurts'.

Writes exactly one line -- the expired-session notice rewritten funny and
painful -- to /output/entry.txt. Stdlib only; writes nowhere else.
"""

import os

LINE = "Your session expired while you were saving. The save button was a suggestion, not a promise."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
