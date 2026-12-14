"""Three percent left, and the battery has seen things.

This script's entire job is to place one fixed line, spoken by
a phone battery near the end of its charge, into entry.txt.
I have not given it inputs, settings, or any source of variety,
because the entry was settled before the code was written and
the grader should receive precisely that text on every run.
The output folder comes from MAKEFUN_OUTPUT_DIR when the harness
provides it, with /output standing by as the default location.
Create the folder if it is missing, write the line, and stop.
"""

import os

# The battery's complaint, held in a single constant so the whole
# entry can be reviewed in one glance. The source wraps onto a
# second line for width only; the value stays one unbroken string.
LINE = (
    "3%. You took 400 photos of a sunset you'll never open. "
    "I remember every one. I have to."
)


def main():
    # Decide where the file belongs, make sure that directory is
    # present, then write the line exactly as it stands above.
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    destination = os.path.join(out, "entry.txt")
    with open(destination, "w", encoding="utf-8") as fh:
        fh.write(LINE)


# Only a direct run triggers the write. Importing this module to
# read the constant leaves the filesystem completely untouched.
if __name__ == "__main__":
    main()
