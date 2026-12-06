"""Write the 2027 chaos forecast line to entry.txt.

The contest wants one line, at most 140 characters,
forecasting how chaotic the 2027 economic crisis will
be. The line has to forecast the 2027 crisis itself,
show a specific scene or figure that could be
photographed or quoted, land in one hearing, make the
chaos believable as economics through jobs, prices,
credit or trade, and need no explanation.

Locked line after three duel judges against the live
rival corpus (545 texts): a daughter's lunchbox
holding plain rice and a laminated photo of chicken,
good for 190 school days. The scene is a picture
inside a picture a columnist can see at once: the
lunchbox opens, the rice is real, the chicken is a
photograph. The 190 school days give the forecast a
precise, falsifiable figure: the crisis is measured
in one school year of lunches, and the lamination
says the substitute is meant to last. Food prices
drive the chain: protein leaves the lunchbox first,
and a printed picture stands in for it. Lunchbox,
laminated, printed photo and 190 school days all had
zero hits in the 545 rival texts checked.
"""

import os

ENTRY = (
    "In 2027 my daughter's lunchbox will hold plain "
    "rice and a laminated photo of chicken, good "
    "for 190 school days."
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
