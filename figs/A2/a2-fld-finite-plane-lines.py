"""A2, Chapter 1, fig:fld-finite-plane-lines. The twelve lines of the plane over F_3, in four classes of parallel lines.

A line is a set {p + t v : t in F_3} with v nonzero. Lines with the same direction v (up to a nonzero factor) are
parallel; each class has three lines, which cover the nine points without overlap. Each line is drawn as in
fig:fld-opening: the real line, reduced mod 3 into the square; each piece is straight and is drawn as one segment
between its ends. The program builds all lines as sets of points and
checks that there are 12 lines, 4 classes of 3, that two points lie on one line, and that two lines of different
classes meet in one point.
"""

from itertools import combinations

import numpy as np

from mhb.figlib import FULL, figure, style

P = 3
PTS = [(x, y) for x in range(P) for y in range(P)]
DIRS = [(1, 0), (0, 1), (1, 1), (1, 2)]
COL = ["series1", "series2", "series3"]


def line(p, v):
    return frozenset(((p[0] + t * v[0]) % P, (p[1] + t * v[1]) % P) for t in range(P))


CLASSES = [sorted({line(p, v) for p in PTS}, key=lambda L: min(L)) for v in DIRS]
ALL = {L for cl in CLASSES for L in cl}
assert len(ALL) == 12 and all(len(cl) == 3 for cl in CLASSES)
assert all(set().union(*cl) == set(PTS) for cl in CLASSES)
assert all(sum(1 for L in ALL if p in L and q in L) == 1 for p, q in combinations(PTS, 2))
assert all(len(L & M) == 1 for i, j in combinations(range(4), 2) for L in CLASSES[i] for M in CLASSES[j])


def wrapped(p, v, lo=-0.5):
    ts = np.linspace(-9, 9, 6000)
    pts = np.stack([p[0] + ts * v[0], p[1] + ts * v[1]], axis=1)
    red = (pts - lo) % P + lo
    out, cur = [], [red[0]]
    for k in range(1, len(red)):
        if np.abs(red[k] - red[k - 1]).max() > 1:
            out.append(np.array(cur))
            cur = []
        cur.append(red[k])
    out.append(np.array(cur))
    return [a for a in out if len(a) > 1 and np.ptp(a, axis=0).max() > 1e-9]


def straight(piece):
    """The two ends of a piece of a wrapped line, after a check that every sample of it lies on their segment."""
    a, b = piece[0], piece[-1]
    off = (piece[:, 0] - a[0]) * (b[1] - a[1]) - (piece[:, 1] - a[1]) * (b[0] - a[0])
    assert np.abs(off).max() < 1e-9
    return np.array([a, b])


ALT = ("Four small three by three grids of points. In each grid three parallel lines are drawn in three colours, "
       "and each point lies on exactly one of them. The directions are horizontal, vertical, the diagonal of "
       "slope 1, and the direction of slope 2, whose lines wrap around the square.")


@figure("a2-fld-finite-plane-lines", size=(FULL, 1.55), panels=4, alt=ALT)
def plane_lines(*cs):
    for c, v, cl in zip(cs, DIRS, CLASSES):
        c.rounded_rect(-0.5, -0.5, P - 0.5, P - 0.5, 0.05, color="light", width=style.GRID)
        for L, col in zip(cl, COL):
            p = min(L)
            assert line(p, v) == L
            for piece in wrapped(p, v):
                c.path(straight(piece), color=col, width=style.CURVE)
            for q in L:
                c.point(q, color=col, r=2.0)
        c.caption = f"direction $({v[0]}, {v[1]})$"
