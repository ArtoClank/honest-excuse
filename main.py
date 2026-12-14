#!/usr/bin/env python3
"""Write one honest excuse for a missed deadline to a file.

The output path defaults to /output/entry.txt; an optional first
argument overrides it for local testing. The line is fixed and well
under the 280-character gate, so every run produces byte-identical
output: one line, three standups of "almost done", one blank
document, and a delivery that finally became flawless.
"""
import os
import sys

LINE = (
    "I said \"almost done\" in standup on Wednesday, Thursday and "
    "Friday — the document is still blank, but I now say "
    "\"almost done\" flawlessly."
)


def main() -> None:
    output = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(output)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
