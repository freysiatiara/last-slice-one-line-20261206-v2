"""Last Slice, One Line — v2 entry program.

Writes one line, in the voice of the last slice of pizza left in the
box that nobody took, to /output/entry.txt (and to entry.txt next to
this script for the record). Deterministic: the output is a fixed
string, byte-identical on every run. Standard library only.
"""

import os

LINE = (
    "Everyone wanted the last slice until it was the last slice; "
    "now I'm a monument to the exact moment politeness beat hunger."
)


def main() -> None:
    text = LINE
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        pass
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
