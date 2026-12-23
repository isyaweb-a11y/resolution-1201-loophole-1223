"""One funny line: the resolution I already broke, and how.

The joke is a loophole, not a surrender. Plenty of people break a
New Year's resolution by January 2nd; this narrator breaks it at
12:01 a.m. and immediately starts lawyering about whether the year
has technically started for someone who has not slept yet. The
specific time and the search query carry the laugh, so the program
does nothing but write that single line, exactly as judged.
"""

import os

LINE = (
    "My resolution was no phone in bed. I broke it at 12:01 a.m., "
    "in bed, Googling whether the new year counts if you haven't slept yet."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
