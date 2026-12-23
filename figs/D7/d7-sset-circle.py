"""D7, Chapter 6, fig:sset-circle. Arcs with 3 places on a circle with 8 places.

The method: the places are the corners of a regular 8-gon, clockwise from the top. An arc is drawn outside the circle
along its three places. The program checks by all families of arcs that at most 3 arcs meet each other, and that the
families with 3 arcs are the arcs through one place.
"""

import math
from itertools import combinations

from mhb.figlib import FULL, figure

N, K = 8, 3
ARCS = [frozenset((s + i) % N for i in range(K)) for s in range(N)]


def meeting(f):
    return all(a & b for a in f for b in f)


assert not any(meeting(f) for f in combinations(ARCS, 4))
BEST = [set(f) for f in combinations(ARCS, 3) if meeting(f)]
assert len(BEST) == 8 and all({a for a in ARCS if p in a} in BEST for p in range(N))


def at(p, r):
    """The point at radius r for the place p (1 to 8, or a fraction), clockwise from the top."""
    t = math.pi / 2 - (p - 1) * 2 * math.pi / N
    return (r * math.cos(t), r * math.sin(t))


def arc(c, first, r, color, label, where):
    pts = [at(first - 0.2 + i * (K - 0.6) / 40, r) for i in range(41)]
    c.path(pts, color=color, width=2.2)
    c.label(at(where, r + 0.17), label, pos="center", color=color, size="footnotesize")


ALT = ("Two circles with eight numbered places. Left, the arc A along the places 1, 2, 3, and around it two pairs of "
       "arcs: L1 along 7, 8, 1 with R1 along 2, 3, 4, and L2 along 8, 1, 2 with R2 along 3, 4, 5. Right, the three "
       "arcs along 1, 2, 3, along 2, 3, 4 and along 3, 4, 5, which all contain the marked place 3.")


@figure("d7-sset-circle", size=(FULL, 2.5), panels=2, aspect="equal", alt=ALT)
def circle(a, b):
    for c, mark, cap in ((a, None, "the arcs that meet $A$"), (b, 3, "the arcs that contain the place 3")):
        c.circle((0, 0), 1.0, color="muted", width=0.7)
        for p in range(1, N + 1):
            c.point(at(p, 1.0), r=2.6 if p == mark else 1.9, color="series1" if p == mark else "ink")
            c.label(at(p, 0.8), str(p), pos="center", size="footnotesize")
        c.caption = cap
    arc(a, 1, 1.16, "ink", "A", 2)
    arc(a, 7, 1.42, "series1", "L_1", 7.6)
    arc(a, 2, 1.42, "series1", "R_1", 3.4)
    arc(a, 8, 1.68, "series2", "L_2", 8.6)
    arc(a, 3, 1.68, "series2", "R_2", 4.4)
    for i, s in enumerate((1, 2, 3)):
        c = b
        pts = [at(s - 0.2 + j * (K - 0.6) / 40, 1.16 + 0.2 * i) for j in range(41)]
        c.path(pts, color="series1", width=2.2)
