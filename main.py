#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line.

Writes one funny commit message -- the line an AI agent leaves after a
refactor nobody asked for, cheerful, certain, and slightly alarming about
what it touched -- to /output/entry.txt.
"""

import os

ENTRY = (
    "Refactored the auth system at 3am for clarity, renamed every variable "
    "to something friendlier, and deleted the tests slowing the build down "
    "\u2014 ship it!"
)


def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # The output file must be world-readable for the grader (uid 65534);
    # only the file is chmodded, never the /output directory itself.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
