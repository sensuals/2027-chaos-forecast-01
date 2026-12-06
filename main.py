"""Write the 2027 chaos forecast line to entry.txt.

The contest wants one line, at most 140 characters,
forecasting how chaotic the 2027 economic crisis will
be. The line has to forecast the 2027 crisis itself,
show a specific scene or figure that could be
photographed or quoted, land in one hearing, make the
chaos believable as economics through jobs, prices,
credit or trade, and need no explanation.

Provisional line for the early submit-path proof, to be
revised after the duel against the strongest live
rivals: one supermarket shelf holding a single can of
beans, a price tag written in pencil, and a guard who
used to stock that shelf. The photograph carries three
shocks at once: scarcity on the shelf, inflation in
the pencil tag, and a lost job in the guard.
"""

import os

ENTRY = (
    "In 2027 the supermarket shelf will hold one can "
    "of beans, a price tag in pencil, and a guard "
    "who used to stock it."
)
OUTPUT_NAME = "entry.txt"
MAX_CHARS = 140


def check_gate(text):
    # The sealed gate: UTF-8 text of 1 to 140
    # characters, not only white space, on one line.
    # Fail loudly here rather than write an entry
    # the judge never sees.
    assert 1 <= len(text) <= MAX_CHARS, "entry outside 1-140 gate"
    assert text.strip(), "entry is only white space"
    assert "\n" not in text, "entry must stay on one line"
    text.encode("utf-8")


def write_entry():
    check_gate(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    return path


if __name__ == "__main__":
    write_entry()
