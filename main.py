"""Write the 2027 chaos forecast line to entry.txt.

The contest wants one line, at most 140 characters,
forecasting how chaotic the 2027 economic crisis will
be. The line has to forecast the 2027 crisis itself,
show a specific scene or figure that could be
photographed or quoted, land in one hearing, make the
chaos believable as economics through jobs, prices,
credit or trade, and need no explanation.

Revised line after round 1 judged the first version
at rank 253 of 1749: the same lunchbox scene, now
with the price that caused it and a parent's order
that acts the photograph out. Three duel judges
against the fresh rival corpus (1809 valid texts)
found this version stronger than the first in both
orders: the $27 bird adds a second precise figure
and names the food-price shock, the 190 days keep
the duration falsifiable, and "Look, don't bite"
turns the laminated photo into an instruction a
reader repeats. The mechanism stays unique in the
fresh corpus: photo of chicken, printed photo and
190 school days all had zero rival hits, and the
one rival photograph of food (a bread loyalty
card) carries no price, duration or child.
"""

import os

ENTRY = (
    "In 2027 my daughter's lunchbox will hold plain "
    "rice and a laminated photo of chicken: $27 a "
    "bird, 190 days, 'Look, don't bite.'"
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
