"""S21, Chapter 6, fig:inx-three (03-inx-three.md).

Three sets A, B and C. In each of the seven regions inside the discs, the sum tells how many times the right side
of the rule for |A u B u C| counts an element of the region: an element in exactly j of the sets is counted
C(j,1) - C(j,2) + C(j,3) times, which is 1, 2 - 1 and 3 - 3 + 1 for j = 1, 2, 3.
"""
import math
from itertools import combinations
from math import comb

from mhb.figlib import FULL, figure, tint

CENTRES = {"A": (-0.55, 0.32), "B": (0.55, 0.32), "C": (0.0, -0.6)}
R = 1.0
TALLY = {1: "1", 2: "2 - 1", 3: "3 - 3 + 1"}
for j in (1, 2, 3):
    terms = [comb(j, k) for k in (1, 2, 3) if comb(j, k)]
    assert sum((-1) ** k * comb(j, k + 1) for k in range(3)) == 1
    assert TALLY[j].replace(" ", "") == "".join(("+" if k % 2 == 0 else "-") + str(t)
                                                  for k, t in enumerate(terms)).lstrip("+")

SPOTS = {"A": (-1.05, 0.6), "B": (1.05, 0.6), "C": (0.0, -1.2), "AB": (0.0, 0.85), "AC": (-0.68, -0.35),
         "BC": (0.68, -0.35), "ABC": (0.0, 0.02)}
for region, p in SPOTS.items():
    for s, (cx, cy) in CENTRES.items():
        assert (math.hypot(p[0] - cx, p[1] - cy) < R - 0.12) == (s in region), (region, s)


@figure("s21-inx-three", size=(FULL * 0.6, 2.5), alt="Three overlapping discs A, B and C. The three regions inside one disc only show 1. The three regions inside exactly two discs show 2 minus 1. The middle region, inside all three discs, shows 3 minus 3 plus 1. Each sum is 1.")
def three(c):
    for s in "ABC":
        c.circle(CENTRES[s], R, color=None, fill=tint("accent", 0.5), opacity=0.3, layer=0)
    for s in "ABC":
        c.circle(CENTRES[s], R, color="ink")
    for region, p in SPOTS.items():
        c.label(p, TALLY[len(region)], pos="center", size="footnotesize")
    c.label((-1.55, 1.15), "A", pos="center")
    c.label((1.55, 1.15), "B", pos="center")
    c.label((0.0, -1.85), "C", pos="center")
