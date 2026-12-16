"""D2, Chapter 12, fig:lgi-opening. The 16 trees on the vertices 1, 2, 3, 4, as 12 paths and 4 stars.

The method: the program decodes the 16 Prüfer codes of length 2 over {1, 2, 3, 4} into trees, checks that they are
16 different edge sets, and sorts them into the paths (largest degree 2) and the stars (one vertex of degree 3). It
checks 12 paths and 4 stars. Each tree is drawn with the four vertices at the corners of a small square, 1 and 2 on
top and 4 and 3 below; the paths are in series1, the stars in series2.
"""

from itertools import product

from mhb.figlib import FULL, figure, style


def decode(code):
    n = len(code) + 2
    deg = [1] * (n + 1)
    for a in code:
        deg[a] += 1
    edges = []
    for a in code:
        leaf = min(v for v in range(1, n + 1) if deg[v] == 1)
        edges.append(frozenset((leaf, a)))
        deg[leaf] -= 1
        deg[a] -= 1
    u, v = [x for x in range(1, n + 1) if deg[x] == 1]
    edges.append(frozenset((u, v)))
    return frozenset(edges)


TREES = {decode(c) for c in product(range(1, 5), repeat=2)}
assert len(TREES) == 16


def maxdeg(t):
    return max(sum(v in e for e in t) for v in range(1, 5))


PATHS = sorted((t for t in TREES if maxdeg(t) == 2), key=lambda t: sorted(tuple(sorted(e)) for e in t))
STARS = sorted((t for t in TREES if maxdeg(t) == 3), key=lambda t: sorted(tuple(sorted(e)) for e in t))
assert len(PATHS) == 12 and len(STARS) == 4

CORNER = {1: (0.0, 0.42), 2: (0.42, 0.42), 3: (0.42, 0.0), 4: (0.0, 0.0)}
ALT = ("Sixteen small trees in two rows of eight. Each has four numbered vertices at the corners of a square, 1 and 2 on "
       "top, 4 and 3 below, joined by three edges. The first twelve trees are paths through all four vertices and are "
       "coloured blue; the last four are stars with one centre joined to the other three and are coloured orange.")


@figure("d2-lgi-opening", size=(FULL, 1.6), alt=ALT)
def opening(c):
    for k, t in enumerate(PATHS + STARS):
        col = "series1" if k < 12 else "series2"
        ox, oy = (k % 8) * 0.68, -(k // 8) * 0.85
        for e in t:
            a, b = sorted(e)
            pa, pb = CORNER[a], CORNER[b]
            c.segment((ox + pa[0], oy + pa[1]), (ox + pb[0], oy + pb[1]), color=col, width=style.CURVE)
        for v, (x, y) in CORNER.items():
            c.circle((ox + x, oy + y), 0.085, color=col, width=style.CTRL, fill="white")
            c.label((ox + x, oy + y), str(v), pos="center", size="tiny")
