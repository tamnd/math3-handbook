"""A9, Chapter 12, fig:wchf-opening. The dimensions of the modules L(a, b) of sl_3 at the dominant lattice points.

The program counts the dimension with semistandard tableaux of the shape (a + b, b), and compares it with the formula
(a + 1)(b + 1)(a + b + 2)/2.
"""

import math
from itertools import combinations_with_replacement as cwr

from mhb.figlib import FULL, figure, tint

S = 1.0
W1 = (S * math.cos(math.radians(30)), S * math.sin(math.radians(30)))
W2 = (0.0, S)


def tableaux(a, b):
    n = 0
    for top in cwr((1, 2, 3), a + b):
        for low in cwr((1, 2, 3), b):
            n += all(low[i] > top[i] for i in range(b))
    return n


POINTS = [(a, b) for a in range(5) for b in range(5) if a + b <= 4] + [(3, 3)]
DIM = {p: tableaux(*p) for p in POINTS}
assert all(d == (a + 1) * (b + 1) * (a + b + 2) // 2 for (a, b), d in DIM.items())
assert DIM[2, 2] == 27 and DIM[3, 3] == 64 and len(DIM) == 16
ALT = ("A wedge of 60 degrees with sixteen circles at the dominant weights of sl_3. The corner has the dimension 1. Along the "
       "lower edge follow 3, 6, 10, 15, and along the left edge 3, 6, 10, 15 as well. Inside are 8, 15, 15, 24, 27, 24, and "
       "farther out 64 at (3, 3). Two arrows from the corner are omega_1 and omega_2.")


def at(p):
    return p[0] * W1[0] + p[1] * W2[0], p[0] * W1[1] + p[1] * W2[1]


@figure("a9-wchf-opening", size=(FULL, 3.6), alt=ALT)
def opening(c):
    c.polygon([(0, 0), at((4.5, 0)), at((4.5, 2.4)), at((2.4, 4.5)), at((0, 4.5))], fill=tint("accent", 0.92),
              color=tint("accent", 0.92), width=0.3)
    c.segment((0, 0), at((4.5, 0)), color="muted", width=0.6)
    c.segment((0, 0), at((0, 4.5)), color="muted", width=0.6)
    c.arrow(at((0.27, 0)), at((0.75, 0)), color="accent", width=1.6)
    c.arrow(at((0, 0.27)), at((0, 0.75)), color="accent", width=1.6)
    for p, d in DIM.items():
        c.circle(at(p), 0.24, fill="white", color="accent" if p in ((2, 2), (3, 3)) else "ink", width=0.9)
        c.label(at(p), str(d), pos="center", size="footnotesize")
    c.label((at((0.52, 0))[0] + 0.05, at((0.52, 0))[1] - 0.12), r"\omega_1", pos="below", size="small", gap=4, color="accent")
    c.label(at((0, 0.5)), r"\omega_2", pos="left", size="small", gap=6, color="accent")
    c.label(at((3, 3)), "(3, 3)", pos="right", size="footnotesize", gap=17)
    c.label(at((4, 0)), "(4, 0)", pos="right", size="footnotesize", gap=17)
    c.label(at((0, 4)), "(0, 4)", pos="left", size="footnotesize", gap=17)
