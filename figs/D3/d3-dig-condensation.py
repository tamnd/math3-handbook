"""D3, Chapter 9, fig:dig-condensation. A directed graph on nine vertices, its strong components and its condensation.

The components: A = {0, 1, 2} with the cycle 0 -> 1 -> 2 -> 0, B = {3, 4, 5} with the cycle 3 -> 4 -> 5 -> 3, and
C = {6, 7, 8} with the cycle 6 -> 7 -> 8 -> 6 and the chord 6 -> 8. The arcs between them: 1 -> 3, 2 -> 6, 5 -> 7,
3 -> 6. The method: the program finds the strong components by mutual reachability, checks that they are A, B and C,
and that the condensation has the arcs AB, AC, BC, so A is a source and C a sink.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from digkit import arc, dot, strong_components  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402

COMP = {"A": [0, 1, 2], "B": [3, 4, 5], "C": [6, 7, 8]}
INNER = [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (6, 7), (7, 8), (8, 6), (6, 8)]
CROSS = [(1, 3), (2, 6), (5, 7), (3, 6)]
ARCS = INNER + CROSS
comps = strong_components(ARCS, range(9))
assert sorted(sorted(x) for x in comps) == sorted(COMP.values())
NAME = {v: k for k, vs in COMP.items() for v in vs}
CARCS = sorted({(NAME[u], NAME[v]) for u, v in ARCS if NAME[u] != NAME[v]})
assert CARCS == [("A", "B"), ("A", "C"), ("B", "C")]
assert not any(v == "A" for _, v in CARCS) and not any(u == "C" for u, _ in CARCS)

# Positions: A on the left, B on top right, C on the bottom right, each a small triangle.
POS = {0: (0.0, 0.0), 1: (0.55, 0.35), 2: (0.55, -0.35),
       3: (1.45, 0.75), 4: (2.05, 0.95), 5: (1.95, 0.35),
       6: (1.45, -0.6), 7: (2.05, -0.35), 8: (2.0, -0.95)}
CPOS = {"A": (0.0, 0.0), "B": (0.9, 0.6), "C": (0.9, -0.6)}
COL = {"A": "series1", "B": "series2", "C": "series3"}
BEND = {(6, 8): 0.25, (8, 6): 0.25}

ALT = ("Two panels. Left: nine dots in three groups of three, each group on a shaded patch of its own color, with "
       "arrows around each group and four arrows from group to group. Right: three dots A, B and C with the arrows "
       "A to B, A to C and B to C.")


def hull(vs, pad=0.2):
    import math
    cx = sum(POS[v][0] for v in vs) / len(vs)
    cy = sum(POS[v][1] for v in vs) / len(vs)
    pts = []
    for k in range(36):
        t = 2 * math.pi * k / 36
        d = max((POS[v][0] - cx) * math.cos(t) + (POS[v][1] - cy) * math.sin(t) for v in vs) + pad
        pts.append((cx + d * math.cos(t), cy + d * math.sin(t)))
    return pts


@figure("d3-dig-condensation", size=(4.4, 1.9), panels=2, alt=ALT)
def condensation(a, b):
    for k, vs in COMP.items():
        a.region(hull(vs), color=COL[k])
    for u, v in ARCS:
        arc(a, POS[u], POS[v], gap=0.1, bend=BEND.get((u, v), 0.0))
    for v, p in POS.items():
        dot(a, p)
    for k in "ABC":
        a.label(hull(COMP[k])[{"A": 18, "B": 9, "C": 27}[k]], k, pos={"A": "left", "B": "above", "C": "below"}[k])
    for u, v in CARCS:
        arc(b, CPOS[u], CPOS[v], gap=0.12, width=style.CURVE)
    for k, p in CPOS.items():
        dot(b, p, {"A": 1, "B": 2, "C": 3}[k], k, pos={"A": "left", "B": "right", "C": "right"}[k], r=3.0)
