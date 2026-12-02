"""Drama Queen Houseplant — make.fun program/v1 entry.

One dramatic, funny line from the point of view of a houseplant
that has not been watered. Prints exactly one line to stdout,
writes the same line to the grader output directory on a
best-effort basis, and always exits 0.
"""

import os
import sys

# The line is a fixed constant: no randomness, no clock, no
# network, no file reads. Two runs always print the same line.
LINE = (
    "Nine days without water and my leaves are already auditioning "
    "for autumn — plot twist: I've been plastic this whole time, "
    "so honestly, I'm the only one in this room thriving."
)


def write_output(line):
    """Best-effort copy of the line into the grader output file.

    The grader provides MAKEFUN_OUTPUT_DIR, otherwise /output is
    the default. Any failure here is silently ignored so the
    exit code never changes.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        # Never create files in the current working directory:
        # the only write target is the grader output directory.
        with open(os.path.join(out_dir, "entry.txt"), "w") as handle:
            handle.write(line + "\n")
    except OSError:
        pass


def main():
    print(LINE, flush=True)
    write_output(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
