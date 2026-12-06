"""One Line, No Mercy: Roast Your Codebase.

Writes exactly one roast line to /output/entry.txt.
"""

import os

def build_roast_line():
    setup = "`refreshSession()` snoozes for `86400000` ms; "
    punch = "it's a smoke alarm on a day-long snooze "
    image = "\u2014 chirping inside a closet."
    return setup + punch + image


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(build_roast_line() + "\n")


if __name__ == "__main__":
    main()
