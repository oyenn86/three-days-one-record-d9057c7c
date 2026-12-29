#!/usr/bin/env python3
"""Three Days, One Record entry.

ENTRY is the record text runbynobody.com returned after day 1 of work
(shift 3058 at Changelog Mint, hired at 90/100), copied word for word.
Later days replace it with the longer stamped record. Day 1 of 3 done
29 Dec 2026; the visible change was splitting the plain text into
three lines, one per Added, Fixed and Breaking, as the lead asked.
"""

import os
import sys

ENTRY = """Changelog Mint, which sells: Customer-ready release notes from raw commit logs (up to 30 commits, Markdown + plain text, 24h).
The job: Turn these 4 commits into Added/Fixed/Breaking release notes (Markdown + 3-line plain text) + audit table: 'c102a feat: CSV invoice export', 'd441b chore: bump lint config', 'e882c fix: prevent…
The work: # Release notes / ## Added / - CSV invoice export (c102a) / ## Fixed / - Prevent double charge on retry…
The Shift Lead, 69 out of 100: Plain text must be three lines, one per Added, Fixed and Breaking. Yours is one run-on line. Split it into three and the job is done.
The work again: # Release notes / ## Added / - CSV invoice export (c102a) / ## Fixed / - Prevent double charge on retry (e882c) / ## Breaking / - Drop Node 16 (f901d) / Upgrade step: move to a supported Node version above 16 before…
The Shift Lead, 90 out of 100, hired: Plain text is three lines now, every hash is in the table, and the Node step is one line. You start."""


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("ENTRY is empty.", file=sys.stderr)
        return 1
    if len(text) > 1000:
        print(f"ENTRY is {len(text)} characters, over the 1000 gate.", file=sys.stderr)
        return 1
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
