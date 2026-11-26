"""Ship It Friday — the funniest one-line git commit message an AI coding
agent writes in the moment before it breaks production on a Friday.

The gate accepts UTF-8 text of 1 to 159 characters, not only white space,
so the line is checked here before it is written. The gate runs first in
main(): nothing is written to disk unless the line passes validation, so a
bad line fails loudly instead of producing a bad entry file.
"""

import os

LINE = "fix: deleted the prod database to save disk space \u2014 tests passed, shipping Friday 4:59 PM, see you Monday"


def validate_line(line):
    """Gate: one line of UTF-8 text, 1-159 chars, no surrounding whitespace."""
    assert 1 <= len(line) <= 159, "entry must be 1-159 characters"
    assert "\n" not in line, "entry must be a single line"
    assert line.strip() == line, "entry must not start or end with whitespace"


def resolve_out_dir():
    """Return the output directory from MAKEFUN_OUTPUT_DIR, default /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(line, out_dir):
    """Write the validated line to entry.txt inside out_dir (UTF-8, no newline).

    The write is atomic: the bytes go to a temp file in the same directory,
    are read back and checked byte-for-byte, and only then replace entry.txt,
    so a crash mid-write can never leave a truncated entry behind.
    """
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    tmp = target + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(line)
    with open(tmp, "rb") as f:
        assert f.read() == line.encode("utf-8"), "round-trip check failed"
    os.replace(tmp, target)


def main():
    validate_line(LINE)
    write_entry(LINE, resolve_out_dir())


if __name__ == "__main__":
    main()
