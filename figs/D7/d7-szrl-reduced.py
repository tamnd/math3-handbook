"""D7, Chapter 4, fig:szrl-reduced. A scheme of a partition with six parts and of its reduced graph.

The fifteen pairs of parts have chosen densities and types. The program checks that each pair has exactly one type and
that the reduced graph has exactly the dense regular pairs as its edges. The scheme is not computed from a graph.
"""

import math
import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from szrlkit import letters  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402

DENSE = {(1, 2): 0.9, (2, 3): 0.6, (1, 3): 0.5, (3, 4): 0.8, (4, 5): 0.6, (5, 6): 0.9, (1, 6): 0.5}   # type 0: kept
BAD = [(2, 5), (4, 6)]                                                                                # not regular
SPARSE = [p for p in combinations(range(1, 7), 2) if p not in DENSE and p not in BAD]                 # density < delta
assert len(DENSE) == 7 and len(SPARSE) == 6 and len(DENSE) + len(BAD) + len(SPARSE) == 15
P = {i: (math.cos(math.radians(150 - 60 * i)), math.sin(math.radians(150 - 60 * i))) for i in range(1, 7)}
R = 0.2


def band(c, p, q, h, **kw):
    dx, dy = q[0] - p[0], q[1] - p[1]
    s = h / math.hypot(dx, dy)
    n = (-dy * s, dx * s)
    c.region([(p[0] + n[0], p[1] + n[1]), (q[0] + n[0], q[1] + n[1]), (q[0] - n[0], q[1] - n[1]),
              (p[0] - n[0], p[1] - n[1])], **kw)


ALT = ("Left: six circles on a ring, numbered 1 to 6. Seven pairs are joined by wide bands in shades of grey, two pairs by "
       "thick dashed lines and six pairs by thin lines, and each circle has a loop outside. Right: six numbered dots at "
       "the same places, joined by seven lines, one for each band.")


@figure("d7-szrl-reduced", size=(FULL, 2.7), panels=2, alt=ALT)
def draw(a, b):
    for (i, j), d in DENSE.items():
        band(a, P[i], P[j], 0.1, color="ink", k=1 - 0.75 * d)
        b.segment(P[i], P[j], width=style.CURVE)
    for i, j in SPARSE:
        a.segment(P[i], P[j], color="muted", width=style.CONSTR)
    for i, j in BAD:
        a.segment(P[i], P[j], color="accent", width=1.8, dash="dashed")
    for i, (x, y) in P.items():
        a.circle((1.27 * x, 1.27 * y), 0.13, color="accent", width=style.VECTOR)
        a.circle((x, y), R, color="ink", fill="FFFFFF", width=style.VECTOR)
        a.label((x, y), str(i), pos="center", size="footnotesize")
        b.point((x, y), r=2.6)
        b.label((1.17 * x, 1.17 * y), str(i), pos="center")
    letters((a, b), 0, -1.62)
