"""Write one funny, realistic 2030 prediction to /output/entry.txt.

The gate requires UTF-8 text of 1 to 160 characters, not only white
space, so the line below is kept as a single tight sentence and its
length is checked before writing. The joke pairs a believable smart
fridge with the very human habit no gadget has cured yet.
"""

import os

# Tightened on revision: dropped the filler, ended on the specific
# "since 11:58" beat so the midnight fridge-stare lands harder.
LINE = (
    "By 2030 my fridge will order the milk and plan the leftovers, "
    "yet I'll still open it at midnight hoping a snack appeared since 11:58."
)


def main():
    assert 1 <= len(LINE) <= 160 and LINE.strip() and "\n" not in LINE
    output_path = "/output/entry.txt"
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
