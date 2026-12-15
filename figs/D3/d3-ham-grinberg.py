"""D3, Chapter 4, fig:ham-grinberg. Grinberg's formula on the pentagonal prism.

The Hamiltonian cycle u_0 u_1 u_2 u_3 u_4 v_4 v_3 v_2 v_1 v_0 leaves four quadrilaterals inside. Outside lie one
quadrilateral, the inner pentagon and the outer face, a pentagon. The method: the program lists the faces of the
plane drawing, checks Euler's formula, sorts the faces by the side of the cycle on which their centers lie, and checks
that the sum of (k - 2)(f'_k - f''_k) is 0.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import edge, key, ring  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

POS = dict(enumerate(ring(5, 1.0) + ring(5, 0.48)))
EDGES = [(i, (i + 1) % 5) for i in range(5)] + [(5 + i, 5 + (i + 1) % 5) for i in range(5)] + \
        [(i, 5 + i) for i in range(5)]
FACES = [[5, 6, 7, 8, 9]] + [[i, (i + 1) % 5, 5 + (i + 1) % 5, 5 + i] for i in range(5)]   # the bounded faces
OUTER = [0, 1, 2, 3, 4]
CYCLE = [0, 1, 2, 3, 4, 9, 8, 7, 6, 5]
CEDGES = {key((CYCLE[i], CYCLE[(i + 1) % 10])) for i in range(10)}
assert CEDGES <= {key(e) for e in EDGES}
assert 10 - len(EDGES) + len(FACES) + 1 == 2


def inside(p, poly):
    x, y, got = p[0], p[1], False
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % len(poly)]
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
            got = not got
    return got


def center(f):
    return (sum(POS[v][0] for v in f) / len(f), sum(POS[v][1] for v in f) / len(f))


POLY = [POS[v] for v in CYCLE]
IN = [f for f in FACES if inside(center(f), POLY)]
OUT = [f for f in FACES if f not in IN] + [OUTER]
assert sorted(len(f) for f in IN) == [4, 4, 4, 4] and sorted(len(f) for f in OUT) == [4, 5, 5]
assert sum(len(f) - 2 for f in IN) == sum(len(f) - 2 for f in OUT) == 8

ALT = ("The pentagonal prism drawn flat: an outer pentagon, an inner pentagon and five spokes. A colored cycle runs "
       "around four sides of the outer pentagon, down a spoke, around four sides of the inner pentagon, and up "
       "another spoke. The four quadrilaterals inside the cycle are shaded in one color and labeled 4; the fifth "
       "quadrilateral and the inner pentagon are shaded in a second color and labeled 4 and 5; the outer face is "
       "labeled 5.")


@figure("d3-ham-grinberg", size=(WIDE * 0.45, 2.0), alt=ALT)
def grinberg(c):
    for f in FACES:
        c.region([POS[v] for v in f], color="series1" if f in IN else "series2")
    for e in EDGES:
        if key(e) in CEDGES:
            edge(c, POS[e[0]], POS[e[1]], color="series1", width=style.CURVE * 1.8)
        else:
            edge(c, POS[e[0]], POS[e[1]], color="ink", width=style.VECTOR)
    for f in FACES:
        c.label(center(f), str(len(f)), pos="center", size="footnotesize")
    c.label((0.95, 0.95), "5", pos="center", size="footnotesize")
    for v, p in POS.items():
        c.point(p, None, r=2.0)
