"""Write the 2027 chaos forecast line to entry.txt.

The contest wants one line, at most 140 characters,
forecasting how chaotic the 2027 economic crisis will
be. The line has to forecast the 2027 crisis itself,
show a specific scene or figure that could be
photographed or quoted, land in one hearing, make the
chaos believable as economics through jobs, prices,
credit or trade, and need no explanation.

Revised again for round 3: the scene moves from a
lunchbox at home to the cafeteria menu board,
where the photograph is the meal on offer. Three
duel judges against the round-1 neighbours and
the fresh rival corpus found this version stronger
than the lunchbox line in both orders: the child
points instead of eating, the $27 bird and the
190 days keep the price shock and its duration,
9,400 children make it a system rather than one
household, and "Pointing is free, lunch isn't"
states the economics in words a reader repeats.
The mechanism stays unique in the corpora: menu
photo, pointing is free and 190 days all had zero
rival hits, and the one rival menu photograph (a
Big Mac board with a hiring note) has no child,
no duration and no line a child would say.
"""

import os

ENTRY = (
    "In 2027 my kid points at the menu photo, $27 a "
    "bird, 190 days, one of 9,400: 'Pointing is "
    "free, lunch isn't.'"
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
