"""D7, Chapter 7, fig:sunf-union-closed. The family of the empty set and all unions of 12, 23, 34, as a diagram, with
the frequencies of the four points. Checked: seven members, closed under unions, frequencies 3, 5, 5, 3 of 7."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

from itertools import combinations  # noqa: E402

GEN = [frozenset({1, 2}), frozenset({2, 3}), frozenset({3, 4})]
FAM = {frozenset()}
for k in range(1, 4):
    for g in combinations(GEN, k):
        FAM.add(frozenset().union(*g))
assert len(FAM) == 7 and all(x | y in FAM for x in FAM for y in FAM)
FREQ = [sum(1 for s in FAM if i in s) for i in range(1, 5)]
assert FREQ == [3, 5, 5, 3]
COVER = [(x, y) for x in FAM for y in FAM if x < y and not any(x < z < y for z in FAM)]
assert len(COVER) == 9

AT = {"": (2.4, 0), "12": (0, 1.1), "23": (2.4, 1.1), "34": (4.8, 1.1), "123": (1.2, 2.2), "234": (3.6, 2.2),
      "1234": (2.4, 3.3)}
KEY = {frozenset(int(d) for d in s): p for s, p in AT.items()}
assert set(KEY) == FAM

ALT = ("A diagram with seven sets on four levels: the empty set at the bottom, then 12, 23, 34, then 123 and 234, and "
       "1234 at the top. Lines join each set with the next larger ones. At the right the numbers of members with the "
       "points 1, 2, 3, 4 are 3, 5, 5, 3 of 7.")


@figure("d7-sunf-union-closed", size=(FULL, 2.6), alt=ALT)
def draw(c):
    for x, y in COVER:
        c.segment(KEY[x], KEY[y], color="ink", width=style.VECTOR)
    for s, (x, y) in AT.items():
        w = 0.24 + 0.09 * max(len(s) - 1, 0)
        c.region([(x - w, y - 0.22), (x + w, y - 0.22), (x + w, y + 0.22), (x - w, y + 0.22)], color="white")
        c.polygon([(x - w, y - 0.22), (x + w, y - 0.22), (x + w, y + 0.22), (x - w, y + 0.22)], fill="white",
                  width=style.VECTOR)
        c.label((x, y), s or r"\emptyset", pos="center")
    for i, f in enumerate(FREQ):
        y = 2.8 - 0.75 * i
        c.label((6.6, y), str(i + 1), pos="center")
        for k in range(7):
            u = 7.0 + 0.36 * k
            box = [(u, y - 0.15), (u + 0.36, y - 0.15), (u + 0.36, y + 0.15), (u, y + 0.15)]
            if k < f:
                c.region(box, color="accent", k=style.REGION_STRONG)
            c.polygon(box, color="muted", width=style.CTRL)
        c.label((7.0 + 2.6, y), rf"\frac{{{f}}}{{7}}", pos="right")
