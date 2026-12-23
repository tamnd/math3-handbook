"""D7, Chapter 5, fig:rmvl-cleaning. A scheme of a partition with five parts before and after the cleaning.

The ten pairs of parts have chosen types. The program checks that each pair has one type and that the kept pairs contain
exactly one triangle. The scheme is not computed from a graph.
"""

import math
import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))

from rmvlkit import R, band, triangles  # noqa: E402

from mhb.figlib import FULL, figure, style  # noqa: E402

DENSE = [(1, 2), (2, 3), (1, 3), (3, 4), (4, 5)]
BAD = [(1, 4), (2, 5)]
SPARSE = [(1, 5), (2, 4), (3, 5)]
assert sorted(DENSE + BAD + SPARSE) == list(combinations(range(1, 6), 2))
assert triangles(range(1, 6), DENSE) == [(1, 2, 3)]
P = {i: (math.cos(math.radians(162 - 72 * i)), math.sin(math.radians(162 - 72 * i))) for i in range(1, 6)}
RAD = 0.24

ALT = ("Two panels with five circles on a ring, V1 to V5. Left: five pairs are joined by gray bands, two pairs by thick "
       "dashed lines, three pairs by thin lines, and each circle has a small loop. Right: only the five gray bands are "
       "left. A thick triangle has its corners in V1, V2 and V3.")


@figure("d7-rmvl-cleaning", size=(FULL, 2.7), panels=2, alt=ALT)
def cleaning(a, b):
    for c in (a, b):
        for i, j in DENSE:
            band(c, P[i], P[j], 0.12, color="ink", k=0.75)
    for i, j in SPARSE:
        a.segment(P[i], P[j], color="muted", width=style.CONSTR)
    for i, j in BAD:
        a.segment(P[i], P[j], color="accent", width=1.8, dash="dashed")
    for i, (x, y) in P.items():
        a.circle((1.3 * x, 1.3 * y), 0.14, color="accent", width=style.VECTOR)
        for c in (a, b):
            c.circle((x, y), RAD, color="ink", fill="white", width=style.VECTOR)
        a.label((x, y), f"V_{i}", pos="center", size="footnotesize")
        b.label((1.42 * x, 1.42 * y), f"V_{i}", pos="center", size="footnotesize")
    t = [(P[1][0] - 0.04, P[1][1] - 0.06), (P[2][0] - 0.08, P[2][1] - 0.02), (P[3][0] - 0.02, P[3][1] + 0.08)]
    b.path(t, color="series1", width=1.6, closed=True)
    for p in t:
        b.point(p, r=R)
