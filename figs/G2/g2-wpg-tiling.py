"""G2, Chapter 4, fig:wpg-tiling. A tile for the group p3, made from a fundamental domain.

(a) The rhombus with corners at the 3-centres O, C1, C2 and C1' is a fundamental domain of p3. We bend the side O C1
into a curve f and copy it by the turn of 120 degrees about O onto the side O C1'. We bend the side C2 C1' into a curve
g and copy it by the turn of 120 degrees about C2 onto the side C2 C1. (b) The copies of the bent tile under p3 fill
the plane with no gaps and no overlaps. The program checks that the tile is a simple polygon, that its area is a third
of the area of a cell, and that each of 600 random points lies in exactly one copy.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint
from wpgkit import rot, wallpaper

G = wallpaper("p3")
O = np.zeros(2)
C1 = np.array([0.5, math.sqrt(3) / 6])
C2 = np.array([0.0, math.sqrt(3) / 3])
C1b = np.array([-0.5, math.sqrt(3) / 6])
R = rot(120)


def bent(p, q, amp, kind, n=40):
    """The points of a curve from p to q: the segment pushed sideways by amp sin(2 pi t) (an S) or amp sin(pi t)
    (a bump)."""
    t = np.linspace(0, 1, n + 1)
    d = q - p
    nrm = np.array([-d[1], d[0]]) / np.linalg.norm(d)
    s = amp * (np.sin(2 * math.pi * t) if kind == "S" else np.sin(math.pi * t) * (1 - 0.6 * t))
    return p + np.outer(t, d) + np.outer(s, nrm)


f = bent(O, C1, 0.075, "S")                  # O -> C1
g = bent(C2, C1b, -0.11, "bump")             # C2 -> C1'
f2 = f @ R.T                                 # O -> C1', the turn of f about O
g2 = (g - C2) @ R.T + C2                     # C2 -> C1, the turn of g about C2
assert np.allclose(f2[-1], C1b) and np.allclose(g2[-1], C1)
TILE = np.vstack([f[:-1], g2[::-1][:-1], g[:-1], f2[::-1][:-1]])   # O, C1, C2, C1', back to O


def area(P):
    x, y = P[:, 0], P[:, 1]
    return 0.5 * float(np.dot(x, np.roll(y, -1)) - np.dot(np.roll(x, -1), y))


def crosses(a, b, c, d):
    def side(p, q, r):
        return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    return side(a, b, c) * side(a, b, d) < 0 and side(c, d, a) * side(c, d, b) < 0


def inside(P, x):
    """Even-odd rule: a ray from x to the right crosses the boundary an odd number of times."""
    a, b = P, np.roll(P, -1, axis=0)
    hit = (a[:, 1] > x[1]) != (b[:, 1] > x[1])
    xs = a[:, 0] + (x[1] - a[:, 1]) * (b[:, 0] - a[:, 0]) / np.where(hit, b[:, 1] - a[:, 1], 1)
    return bool(np.sum(hit & (xs > x[0])) % 2)


m = len(TILE)
for i in range(m):
    for j in range(i + 2, m):
        if (j + 1) % m != i:
            assert not crosses(TILE[i], TILE[(i + 1) % m], TILE[j], TILE[(j + 1) % m]), (i, j)
cell = abs(G.u[0] * G.v[1] - G.u[1] * G.v[0])
assert math.isclose(abs(area(TILE)), cell / 3, rel_tol=1e-9)
assert math.isclose(abs(area(np.array([O, C1, C2, C1b]))), cell / 3, rel_tol=1e-9)
rng = np.random.default_rng(3)
for x in rng.uniform(-0.6, 1.6, size=(600, 2)):
    hits = sum(inside(TILE @ A.T + c, x) for A, c in G.elements(4))
    assert hits == 1, (x, hits)

COLOURS = ["series1", "series2", "series3"]

ALT = ("Two panels. (a) A rhombus with corners O, C1, C2 and C1' drawn dashed, and over it a tile with curved sides: "
       "the side from O to C1 is an S-shaped curve f, and the side from O to C1' is the same curve turned by 120 "
       "degrees about O; the side from C2 to C1' is a bump g, and the side from C2 to C1 is the bump turned by 120 "
       "degrees about C2. (b) Copies of the tile in three colours, one colour for each of the three turns of the "
       "point group, fill the plane. Three copies meet at each point of the kind of O, C1 or C2.")


@figure("g2-wpg-tiling", size=(FULL, 2.3), panels=2, alt=ALT)
def tiling(a, b):
    a.view(-0.75, 0.75, -0.2, 0.78)
    a.path([O, C1, C2, C1b], color="muted", width=0.5, dash="dashed", closed=True)
    a.path(list(TILE), color="ink", width=0.9, closed=True, fill=tint("series1", 0.75))
    for p, lab, pos in ((O, "O", "below"), (C1, "C_1", "right"), (C2, "C_2", "above"), (C1b, "C_1'", "left")):
        a.point(p, lab, pos=pos)
    a.label(f[len(f) // 4], "f", pos="below right", size="small")
    a.label(g[len(g) // 2], "g", pos="above left", size="small")
    a.caption = "a fundamental domain, bent"

    win = (-0.9, 1.6, -0.75, 1.0)
    b.view(*win)
    for k, (A, c0) in enumerate(G.reps):
        for t in G.translations(4):
            P = TILE @ A.T + c0 + t
            ctr = P.mean(axis=0)
            if win[0] - 0.6 < ctr[0] < win[1] + 0.6 and win[2] - 0.6 < ctr[1] < win[3] + 0.6:
                b.path(list(P), color="ink", width=0.5, closed=True, fill=tint(COLOURS[k], 0.6))
    b.caption = "the copies under p3"
