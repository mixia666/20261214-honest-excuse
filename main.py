"""Write one honest excuse to /output/entry.txt.

One line under the 280-character gate: the excuse for missing a
deadline that is honest enough to work. Deterministic, standard
library only.
"""

import os

MAX_CHARS = 280

LINE = (
    "I missed it because I built the impressive version nobody asked "
    "for, then had to build the boring one you did \u2014 it's coming "
    "at 3, tested, no garnish.\n"
)


def validate(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1 to %d characters, got %d" % (MAX_CHARS, len(text)))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text.rstrip("\n"):
        raise ValueError("entry must be a single line")
    if text.rstrip("\n") != text.rstrip():
        raise ValueError("entry must not have trailing whitespace")
    # An excuse a boss can accept needs a concrete recovery time;
    # guard it so the line never degrades into a bare apology.
    if "at 3" not in text:
        raise ValueError("entry must name when the work will land")
    text.encode("utf-8")


def main():
    validate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
