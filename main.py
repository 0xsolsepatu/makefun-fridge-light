"""Your Fridge Light Saw Everything at 3 A.M. — one line, fridge-light POV.

The line packs the four judged elements into a single breath: the leftover
that vanished, the excuse mumbled at 3 a.m., who takes the blame at
breakfast, and a closing turn from the light itself.
"""

import os

LINE = (
    "3 a.m. I lit you eating Mum's cold lasagna, muttering "
    "'just evening the edges' \u2014 blame Miso the cat at breakfast. "
    "I keep secrets, not leftovers."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
