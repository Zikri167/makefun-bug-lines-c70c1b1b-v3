"""Self-incriminating bug line entry.

Writes one fixed bug-report subject line, with no trailing newline,
to /output/entry.txt when that directory exists, otherwise to
./entry.txt in the current working directory.
"""

import os

LINE = "BUG: My doorbell camera caught me stealing my own packages -- I forgot I ordered them."


def validate(line):
    """Check length, single-line shape, padding, and printable ASCII."""
    if not isinstance(line, str) or not line:
        raise ValueError("line must be a non-empty string")
    if len(line) > 200:
        raise ValueError("line length must be between 1 and 200 characters")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("line must be a single line without tabs")
    if line != line.strip() or "  " in line:
        raise ValueError("line must not have padding or double spaces")
    if not line.startswith("BUG: "):
        raise ValueError("line must start with the bug-report prefix")
    for ch in line:
        if not 32 <= ord(ch) <= 126:
            raise ValueError("line must be printable ASCII")


def main():
    """Validate the line, then write it exactly as-is."""
    validate(LINE)
    if os.path.isdir("/output"):
        path = "/output/entry.txt"
    else:
        path = "./entry.txt"
    with open(path, "w", encoding="ascii", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
