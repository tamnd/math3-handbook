"""T8, Chapter 7, fig:dsie-slice. The part of the square and of the cube where the mean of the coordinates differs
from 1/2 by at most 1/20.

The program computes the area 0.19 and the volume 0.22275 with the formula for V_m(t), and checks the hexagons of the
cube: their corners lie on the edges of the cube and on the planes x + y + z = 1.35 and 1.65.
"""

from math import comb, factorial

from mhb.figlib import Camera, figure


def V(m, t):
    return sum((-1) ** i * comb(m, i) * max(0.0, t - i) ** m for i in range(m + 1)) / factorial(m)


assert abs(V(2, 1.1) - V(2, 0.9) - 0.19) < 1e-12
assert abs(V(3, 1.65) - V(3, 1.35) - 0.22275) < 1e-12


def hexagon(s):
    """The corners of the section x + y + z = s of the unit cube, for 1 <= s <= 2, in order around it."""
    t = s - 1
    pts = [(1, t, 0), (1, 0, t), (t, 0, 1), (0, t, 1), (0, 1, t), (t, 1, 0)]
    assert all(abs(sum(p) - s) < 1e-12 and sorted(p)[2] == 1 and sorted(p)[0] == 0 for p in pts)
    return pts


CAM = Camera(-35.0, 22.0)


def proj(p):
    u, v = CAM.project(p)
    return (float(u), float(v))


CUBE = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0), (0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)]
EDGES = [(a, b) for a in range(8) for b in range(a + 1, 8)
         if sum(abs(p - q) for p, q in zip(CUBE[a], CUBE[b])) == 1]
assert len(EDGES) == 12
HIDDEN = {min(range(8), key=lambda k: float(CAM.depth(CUBE[k])))}  # the corner farthest from the eye
XS = [proj(p)[0] for p in CUBE]
YS = [proj(p)[1] for p in CUBE]

ALT = ("Left: the unit square with a band along the diagonal from (0, 1) to (1, 0), between the lines x + y = 0.9 and "
       "x + y = 1.1. Right: the unit cube with a slab between two parallel hexagons, the sections "
       "x + y + z = 1.35 and x + y + z = 1.65.")


@figure("t8-dsie-slice", size=(4.8, 2.4), panels=2, aspect="equal", alt=ALT)
def plot(a, b):
    a.view(-0.25, 1.25, -0.25, 1.25)
    a.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=0.7)
    a.region([(0, 0.9), (0.9, 0), (1, 0), (1, 0.1), (0.1, 1), (0, 1)], color="accent", edge="accent", width=0.5)
    a.label((0, 0), "0", pos="below left", size="footnotesize")
    a.label((1, 0), "1", pos="below", size="footnotesize")
    a.label((0, 1), "1", pos="left", size="footnotesize")
    b.view(min(XS) - 0.12, max(XS) + 0.12, min(YS) - 0.12, max(YS) + 0.12)
    for i, j in EDGES:
        if i in HIDDEN or j in HIDDEN:
            continue
        b.path([proj(CUBE[i]), proj(CUBE[j])], color="ink", width=0.7)
    lo, hi = hexagon(1.35), hexagon(1.65)
    for k in range(6):
        b.region([proj(lo[k]), proj(lo[(k + 1) % 6]), proj(hi[(k + 1) % 6]), proj(hi[k])], color="accent", edge=None)
    b.polygon([proj(p) for p in lo], color="accent", width=0.6)
    b.polygon([proj(p) for p in hi], color="accent", width=0.6)
    for i, j in EDGES:
        if i in HIDDEN or j in HIDDEN:
            b.path([proj(CUBE[i]), proj(CUBE[j])], color="muted", width=0.5, dash="dashed")
