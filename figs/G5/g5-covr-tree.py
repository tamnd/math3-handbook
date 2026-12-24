"""G5, Chapter 4, fig:covr-tree. The Cayley graph of F_2 over the figure eight, and the lift of a commutator.

(a) As in fig:svk-cayley-tree, a reduced word w is drawn at the point reached by the walk that reads w, where the n-th
letter moves by (1/2)^(n-1) to the right (a), up (b), left (a^{-1}) or down (b^{-1}); the words of length at most 4
are drawn. The walk from 1 that reads a b a^{-1} b^{-1} is thick. (b) The figure eight, two unit circles with centres
(-1, 0) and (1, 0) that touch at x_0 = (0, 0); the loop a runs round the left circle and b round the right circle.
Each circle has length 2 pi, and the open star U is the set of the points at distance less than pi from x_0 along the
circles, the figure eight without the points (-2, 0) and (2, 0). The program checks that the walk visits five
distinct vertices, so it ends at the vertex a b a^{-1} b^{-1} and not at 1, and that U leaves out exactly the two
points opposite x_0.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

DEPTH = 4
STEP = {"a": (1, 0), "b": (0, 1), "A": (-1, 0), "B": (0, -1)}
INV = {"a": "A", "A": "a", "b": "B", "B": "b"}
WORD = "abAB"

POS = {"": np.zeros(2)}
EDGES = []
frontier = [""]
for n in range(1, DEPTH + 1):
    nxt = []
    for w in frontier:
        for x in "abAB":
            if w and INV[w[-1]] == x:
                continue
            v = w + x
            POS[v] = POS[w] + 0.5 ** (n - 1) * np.array(STEP[x], float)
            EDGES.append((w, v))
            nxt.append(v)
    frontier = nxt
assert len(POS) == 161
WALK = [WORD[:k] for k in range(len(WORD) + 1)]
assert all(w in POS for w in WALK)
assert len({tuple(np.round(POS[w], 9)) for w in WALK}) == 5
assert not np.allclose(POS[WORD], POS[""])


def dist_along(side, t):
    """Distance from x_0 along its circle of the point at angle t (degrees, at the centre of the circle)."""
    t0 = 0 if side == "L" else 180
    d = abs((t - t0 + 180) % 360 - 180)
    return math.radians(d)


OUT = [(side, t) for side in "LR" for t in np.arange(0, 360, 0.5) if dist_along(side, t) >= math.pi - 1e-9]
assert sorted(OUT) == [("L", 180.0), ("R", 0.0)]

ALT = ("Two panels. In the first, a tree drawn in the plane: from a centre dot marked 1 four edges go right, up, "
       "left and down, and from each end three edges half as long go on, and so on, with four levels of edges in "
       "all. A thick walk goes right, up, left and down and stops at a vertex that is not 1. In the second, a figure "
       "eight: two circles a and b that touch at x_0, drawn thick except for two hollow dots at the far ends.")


@figure("g5-covr-tree", size=(FULL * 0.85, 2.3), panels=2, ratios=(1.15, 1.0), share=False, alt=ALT)
def plot(a, b):
    for w, v in EDGES:
        n = len(v)
        horiz = v[-1] in "aA"
        a.segment(POS[w], POS[v], color="muted" if horiz else "ink", width=(1.0, 0.8, 0.6, 0.45)[n - 1])
    for w, p in POS.items():
        a.point(p, r=(2.0, 1.5, 1.1, 0.8, 0.55)[len(w)], color="ink")
    a.path([POS[w] for w in WALK], color="accent", width=2.0)
    a.point(POS[""], r=2.0)
    a.label(POS[""], "1", pos="below left", size="footnotesize")
    a.label((POS[""] + POS["a"]) / 2 + np.array([0.2, 0]), "a", pos="below", size="footnotesize")
    a.label((POS["a"] + POS["ab"]) / 2, "b", pos="right", size="footnotesize")
    a.point(POS[WORD], r=1.8, color="accent")
    tag = np.array([1.55, 1.25])
    a.segment(POS[WORD], tag, color="accent", width=0.4)
    a.label(tag, "a b a^{-1} b^{-1}", pos="above right", size="footnotesize")
    for cx, lab in ((-1, "a"), (1, "b")):
        b.circle((cx, 0), 1, color="accent", width=1.6)
        b.label((cx, 1), lab, pos="above", size="footnotesize")
    b.point((-2, 0), r=1.8, hollow=True, color="accent")
    b.point((2, 0), r=1.8, hollow=True, color="accent")
    b.point((0, 0), r=1.8)
    b.label((0, -0.85), "x_0", pos="center", size="footnotesize")
    b.label((-1, 0), "U", pos="center", color="accent", size="footnotesize")
