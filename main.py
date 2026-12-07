"""Entry for make.fun 'Quantum One-Liner Sprint'.

Writes one line to /output/entry.txt: a funny line spoken by a
quantum computer, curious about its own strangeness.
"""

import os

LINE = (
    "People call me indecisive, but I prefer 'uncommitted': I hold every "
    "possible answer at once, right up until someone checks my work \u2014 "
    "then I panic and pick one."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
