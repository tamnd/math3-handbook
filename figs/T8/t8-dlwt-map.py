"""T8, Chapter 4, fig:dlwt-map. Five numbers, the pairs with a published proof of independence, and the other pairs.

The program checks the count: 10 pairs, one of them (pi and e^pi, Nesterenko 1996) with a solid line.
"""

from itertools import combinations
from math import cos, radians, sin

from mhb.figlib import figure, tint

NAMES = [("e", True), (r"\pi", True), (r"e^\pi", False), (r"2^{\sqrt2}", False), (r"\log2", True)]
POS = [(1.9 * cos(radians(90 - 72 * k)), 1.25 * sin(radians(90 - 72 * k))) for k in range(5)]
PAIRS = list(combinations(range(5), 2))
KNOWN = {(1, 2)}
assert len(PAIRS) == 10 and KNOWN < set(PAIRS) and {NAMES[k][0] for k in (1, 2)} == {r"\pi", r"e^\pi"}
assert [n for n, own in NAMES if own] == ["e", r"\pi", r"\log2"]

ALT = ("Five boxes on an oval with the numbers e, pi, e to the pi, 2 to the sqrt 2, log 2. The boxes of e, pi and log 2 are "
       "filled. A solid line joins pi and e to the pi. Dashed lines join the nine other pairs.")


@figure("t8-dlwt-map", size=(4.55, 2.6), alt=ALT)
def plot(c):
    c.view(-2.5, 2.5, -1.35, 1.55)
    for i, j in PAIRS:
        if (i, j) in KNOWN:
            c.segment(POS[i], POS[j], color="accent", width=1.6)
        else:
            c.segment(POS[i], POS[j], color="muted", width=0.5, dash="dashed")
    for (name, own), (x, y) in zip(NAMES, POS):
        box = [(x - 0.36, y - 0.2), (x + 0.36, y - 0.2), (x + 0.36, y + 0.2), (x - 0.36, y + 0.2)]
        c.polygon(box, fill=tint("accent", 0.7) if own else "white", color="ink", width=0.8)
        c.label((x, y), name, pos="center")
