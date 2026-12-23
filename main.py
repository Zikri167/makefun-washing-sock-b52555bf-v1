#!/usr/bin/env python3
"""One-line excuse from a washing machine that ate one sock.

The whole program is deliberately boring on purpose: one fixed line,
no randomness, no network, and nothing beyond the standard library, so
every run produces exactly the same result. The line is written as
UTF-8 to /output/entry.txt; if that folder cannot be created or opened
(for example when running the script by hand outside the judging
sandbox), the same text lands in a local entry.txt next to wherever the
script was launched from, so a manual test still leaves a file behind
to inspect. Either way the identical line is also printed to stdout.
"""

import os

LINE = (
    "I kept the grey crew sock as a late fee: nine years, zero filter "
    "cleanings, and you still slam my door like I owe you."
)


def main() -> None:
    # Cheap sanity guards before touching the filesystem: the bounty
    # wants a single line of 1-160 characters, so fail loudly here
    # rather than writing a file the gate would reject anyway.
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    # Preferred destination is the sandbox output folder. Any OSError
    # along the way (missing permission, read-only mount, and so on)
    # drops through to the local fallback file in the except branch.
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
