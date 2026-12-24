"""D7, Chapter 6, fig:sset-cube. A down-shift in the 3-cube.

The method: the vertices are the subsets of {1, 2, 3}, and the element 3 is the vertical direction. The down-shift is
computed from its definition, and the program checks the numbers 3 and 5 of the edges inside, and that 5 is the
largest number for five vertices.
"""

import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ssetkit import covers, level, name  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

SETS = [s for k in range(4) for s in level(3, k)]
EDGES = covers(SETS)
BEFORE = {(), (3,), (1, 2), (1, 3), (2, 3)}
AFTER = set()
for s in BEFORE:
    t = tuple(x for x in s if x != 3)
    AFTER.add(s if 3 in s and t in BEFORE else t)


def inside(f):
    return [(a, b) for a, b in EDGES if a in f and b in f]


assert len(EDGES) == 12 and len(AFTER) == 5 and AFTER == {(), (1,), (2,), (3,), (1, 2)}
assert len(inside(BEFORE)) == 3 and len(inside(AFTER)) == 5
assert max(len(inside(set(f))) for f in combinations(SETS, 5)) == 5


def at(s):
    return (1.5 * (1 in s) + 0.75 * (2 in s), 0.55 * (2 in s) + 1.35 * (3 in s))


SIDE = {(): "below left", (1,): "below right", (2,): "above left", (3,): "above left", (1, 2): "right",
        (1, 3): "below right", (2, 3): "above left", (1, 2, 3): "above right"}
ALT = ("Two drawings of a cube with the subsets of 1, 2, 3 at the corners and the element 3 upward. Left, five filled "
       "corners: the empty set, 3, 12, 13, 23, with thick edges from 3 to the empty set, to 13 and to 23. Right, five "
       "filled corners: the empty set, 1, 2, 3, 12, with the four thick edges of the bottom face and the edge from the "
       "empty set to 3.")


@figure("d7-sset-cube", size=(FULL, 2.2), panels=2, aspect="equal", alt=ALT)
def cube(a, b):
    for c, f, cap in ((a, BEFORE, "3 edges inside"), (b, AFTER, "5 edges inside")):
        thick = inside(f)
        for s, t in EDGES:
            if (s, t) not in thick:
                c.segment(at(s), at(t), color="muted", width=0.6)
        for s, t in thick:
            c.segment(at(s), at(t), color="accent", width=2.4)
        for s in SETS:
            c.point(at(s), r=2.8 if s in f else 1.8, color="accent" if s in f else "ink", hollow=s not in f)
            c.label(at(s), name(s), pos=SIDE[s], size="footnotesize", gap=4.5)
        c.caption = cap
