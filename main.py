#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts — make.fun bounty.

Writes exactly one line (123 characters, within the 1-199 gate) to
/output/entry.txt: the 'your session has expired, please log in again'
notice, rewritten as funny and as painful as possible. The setup is
the familiar notice itself, so nothing telegraphs the punchline, and
the joke lands on its final words: forty minutes of unsaved work,
promoted to a cautionary tale.
"""

from pathlib import Path

LINE = (
    "Your session has expired. Please log in again \u2014 your forty minutes "
    "of unsaved work have been promoted to a cautionary tale."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")
    # The grader reads /output as another user, so the file must be
    # world-readable (mode 0644) before the program exits.
    output.chmod(0o644)
    print(LINE)


if __name__ == "__main__":
    main()
