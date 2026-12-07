"""Write the 2027 chaos forecast line to entry.txt.

The contest wants one line, at most 140 characters,
forecasting how chaotic the 2027 economic crisis will
be. The line has to forecast the 2027 crisis itself,
show a specific scene or figure that could be
photographed or quoted, land in one hearing, make the
chaos believable as economics through jobs, prices,
credit or trade, and need no explanation.

Revised again for round 4: the scene moves from
the cafeteria to the clinic counter, where the
crisis is arithmetic a reader can check. Dad's
pills jump from $41 to $118; his $847 pension
minus $791 rent leaves $56, which is $62 short
of the pills alone. Sixty-eight seniors splitting
tablets at Clinic 9 turns one household's shortfall
into a system, and "Half a pill, full rent" states
the trade in words a reader repeats. Three duel
judges against the round-1 neighbours and the
fresh rival corpus found this version stronger
than the menu-board line in both orders, with a
better record against the same neighbours and
fresh rivals: the price jump gives the chaos a
cause, the pension and rent give it a chain, and
the split tablets give it a photograph.
"""

import os

ENTRY = (
    "2027: Dad's pills $41 to $118; pension $847, "
    "rent $791, $56 left, $62 short. 68 seniors "
    "split tablets, Clinic 9: 'Half a pill, full "
    "rent.'"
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
