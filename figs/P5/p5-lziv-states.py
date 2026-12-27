"""P5, Chapter 6, fig:lziv-states. The phrases of the text 1011010100010 with their lengths and their states for k = 1.

The state of a phrase is the letter before it. The program parses the text, finds the groups with the same length and
the same state, and checks that there are four and that the largest one has the phrases 11, 00 and 10.
"""

import math
from collections import defaultdict

from mhb.figlib import FULL, figure, tint

TEXT = "1011010100010"
PHRASES, w = [], ""
for a in TEXT:
    w += a
    if w not in PHRASES:
        PHRASES.append(w)
        w = ""
assert PHRASES == ["1", "0", "11", "01", "010", "00", "10"] and w == ""
STATES = ["", *(v[-1] for v in PHRASES[:-1])]
GROUPS = defaultdict(list)
for v, s in zip(PHRASES[1:], STATES[1:]):
    GROUPS[len(v), s].append(v)
assert len(GROUPS) == 4 and GROUPS[2, "0"] == ["11", "00", "10"]
assert abs(sum(len(g) * math.log2(len(g)) for g in GROUPS.values()) - 4.75) < 6e-3

ALT = ("Seven boxes in a row with the phrases 1, 0, 11, 01, 010, 00 and 10. Below them are two rows of numbers. The row"
       " of the lengths has 1, 1, 2, 2, 3, 2, 2. The row of the states is empty for the first box and then has 1, 0, "
       "1, 1, 0, 0. The boxes 11, 00 and 10 have a colour.")

GAP, H = 0.45, 0.8


@figure("p5-lziv-states", size=(FULL, 1.5), alt=ALT)
def states(c):
    x = 0.0
    c.label((-0.25, -0.5), r"\ell", pos="left")
    c.label((-0.25, -1.15), "s", pos="left")
    for v, s in zip(PHRASES, STATES):
        width = 0.62 * len(v) + 0.2
        big = (len(v), s) == (2, "0")
        c.polygon([(x, 0), (x + width, 0), (x + width, H), (x, H)], color="ink", width=0.8,
                  fill=tint("accent", 0.75) if big else None)
        for i, a in enumerate(v):
            c.label((x + 0.1 + 0.62 * (i + 0.5), H / 2), a, pos="center")
        c.label((x + width / 2, -0.5), str(len(v)), pos="center")
        if s:
            c.label((x + width / 2, -1.15), s, pos="center")
        x += width + GAP
