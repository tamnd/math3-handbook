"""D7, Chapter 1, fig:tstb-furedi. The blow-up of the pentagon with parts of size 2, and the two parts V_1 and V_2 that
the construction of Section 1.3 finds.

The program takes the first vertex x_1 of largest degree, computes V_1 (the vertex x_1 and its non-neighbors) and
V_2 = N(x_1), and checks the sizes 6 and 4, the four edges inside V_1, that V_2 has no edge, and that the number of
inner edges is at most 25 - 20 = 5.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from tstbkit import R, blowup, nbrs  # noqa: E402

from mhb.figlib import figure, style, tint  # noqa: E402

PARTS, EDGES = blowup(2)
V = [v for p in PARTS for v in p]
NB = nbrs(V, EDGES)
X = V[0]
assert len(NB[X]) == max(len(NB[v]) for v in V) == 4
V2 = [v for v in V if v in NB[X]]
V1 = [v for v in V if v not in NB[X]]
IN1 = [e for e in EDGES if e[0] in V1 and e[1] in V1]
IN2 = [e for e in EDGES if e[0] in V2 and e[1] in V2]
CROSS = [e for e in EDGES if e not in IN1 and e not in IN2]
assert (len(V1), len(V2), len(IN1), len(IN2), len(CROSS)) == (6, 4, 4, 0, 16)
assert len(IN1) + len(IN2) <= 25 - len(EDGES) == 5

# V_2 is the upper row with the pairs 1 and 4. In V_1 the pair 0 is in the middle, the pairs 2 and 3 are at the ends.
POS = {(1, 0): (-1.5, 1.35), (1, 1): (-0.9, 1.35), (4, 0): (0.9, 1.35), (4, 1): (1.5, 1.35),
       (0, 0): (-0.35, 0.1), (0, 1): (0.35, 0.1),
       (2, 0): (-2.1, -0.35), (2, 1): (-1.65, -0.85), (3, 0): (2.1, -0.35), (3, 1): (1.65, -0.85)}
assert set(POS) == set(V)

ALT = ("An upper shaded set V_2 with four dots and a lower shaded set V_1 with six dots, one of them the large "
       "dot x_1. Sixteen thin lines go between the sets. Inside V_1 four thick colored lines join the two dots "
       "at the left end to the two dots at the right end. No line is inside V_2.")


@figure("d7-tstb-furedi", size=(4.24, 2.3), alt=ALT)
def furedi(c):
    c.rounded_rect(-2.5, 1.1, 2.5, 1.6, 0.25, color=None, fill=tint("series2", 0.82), layer=0)
    c.rounded_rect(-2.5, -1.15, 2.5, 0.38, 0.25, color=None, fill=tint("series1", 0.85), layer=0)
    for u, v in CROSS:
        c.segment(POS[u], POS[v], color="muted", width=style.CTRL)
    for u, v in IN1:
        c.segment(POS[u], POS[v], color="series1", width=1.8)
    for v in V:
        c.point(POS[v], r=3.8 if v == X else R, color="series1" if v == X else "ink")
    c.label(POS[X], "x_1", pos="below", gap=5.0)
    c.label((-2.5, -0.4), "V_1", pos="left")
    c.label((-2.5, 1.35), "V_2", pos="left")
