"""S7, Chapter 4, fig:symm-turn-orders. Shapes with turn symmetry and their orders: the letter S (order 2), a three
armed spinner (order 3), a square (order 4) and a regular hexagon (order 6). The small arc next to each shape
shows its smallest turn: 180, 120, 90 and 60 degrees.

Method: each shape is built from one part and its turns (rotate()); the asserts check that the smallest turn sends
the shape onto itself and that order times smallest turn is 360 degrees.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_symm import LIGHT, SHADE, kid, polar, regular, rotate, same_set  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

XS = (0.0, 3.4, 6.8, 10.2)
S_SHAPE = [(-0.9, 0.9), (0.9, 0.9), (0.9, 0.55), (-0.55, 0.55), (-0.55, 0.175), (0.9, 0.175), (0.9, -0.9),
           (-0.9, -0.9), (-0.9, -0.55), (0.55, -0.55), (0.55, -0.175), (-0.9, -0.175)]
ARM = [(0.0, 0.0), (1.0, 0.0), (1.0, 0.35), (0.35, 0.35), (0.15, 0.25)]
SPIN = [[rotate(p, (0, 0), 120 * k) for p in ARM] for k in range(3)]
SQ = regular(4, (0, 0), 1.0, 45)
HEX = regular(6, (0, 0), 1.0, 90)
TURNS = {2: 180, 3: 120, 4: 90, 6: 60}
for n, pts in ((2, S_SHAPE), (3, [p for a in SPIN for p in a[1:]]), (4, SQ), (6, HEX)):
    assert same_set([rotate(p, (0, 0), TURNS[n]) for p in pts], pts)
    assert n * TURNS[n] == 360


@figure("s7-symm-turn-orders", size=(FULL, 1.7), alt="Four shapes: a blocky letter S with order 2 and smallest turn 180 degrees, a spinner with three arms with order 3 and 120 degrees, a square with order 4 and 90 degrees, and a regular hexagon with order 6 and 60 degrees.")
def symm_turn_orders(c):
    kid(c, "normalsize")
    x = XS[0]
    c.polygon([(x + a, b) for a, b in S_SHAPE], fill=LIGHT, width=0.9)
    x = XS[1]
    for k, arm in enumerate(SPIN):
        c.polygon([(x + a, b) for a, b in arm], fill=SHADE if k == 0 else LIGHT, width=0.9)
    c.polygon([(XS[2] + a, b) for a, b in SQ], fill=LIGHT, width=0.9)
    c.polygon([(XS[3] + a, b) for a, b in HEX], fill=LIGHT, width=0.9)
    for x, n in zip(XS, (2, 3, 4, 6)):
        c.point((x, 0), r=1.8)
        c.arc((x, 0), 1.5, 20, 20 + TURNS[n], color="accent", width=1.0)
        c.arrow(polar((x, 0), 1.5, 12 + TURNS[n]), polar((x, 0), 1.5, 20 + TURNS[n]), color="accent", width=1.0)
        c.text((x, -1.55), f"order {n}", size="normalsize")
        c.label((x, -1.9), f"{TURNS[n]}^\\circ", pos="center")
