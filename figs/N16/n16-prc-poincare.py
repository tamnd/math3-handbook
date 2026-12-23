"""N16, Chapter 2, fig:prc-poincare. The space X as a rectangle, a set A, the part B of A whose points never come back
to A, and three preimages of B. The preimages are drawn as sets of different form with the same area. The program
checks that the areas are equal, that the sets are pairwise disjoint, and that no preimage meets B. It draws a
situation that the proof excludes when the area of B is positive.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure, tint

ALT = ("A rectangle X with a large rounded set A on its left. Inside A a small shaded set B. Three more shaded sets of "
       "the same area as B, marked T to the minus 1 of B, T to the minus 2 of B and T to the minus 3 of B, lie apart "
       "from each other. The first one lies partly in A.")
AREA = 0.42


def blob(cx, cy, stretch, turn, wave, phase):
    """A closed curve round (cx, cy) with the area AREA."""
    t = np.linspace(0, 2 * math.pi, 240, endpoint=False)
    r = 1 + wave * np.cos(3 * t + phase)
    x, y = stretch * r * np.cos(t), r * np.sin(t) / stretch
    p = np.stack([math.cos(turn) * x - math.sin(turn) * y, math.sin(turn) * x + math.cos(turn) * y], axis=1)
    return p * math.sqrt(AREA / area(p)) + (cx, cy)


def area(p):
    q = np.roll(p, -1, axis=0)
    return abs(np.sum(p[:, 0] * q[:, 1] - p[:, 1] * q[:, 0])) / 2


def inside(p, poly):
    """The points p that lie in the polygon, by crossings of a ray."""
    q = np.roll(poly, -1, axis=0)
    out = np.zeros(len(p), dtype=bool)
    for (x0, y0), (x1, y1) in zip(poly, q):
        if y0 != y1:
            cut = (y0 > p[:, 1]) != (y1 > p[:, 1])
            out ^= cut & (p[:, 0] < x0 + (p[:, 1] - y0) * (x1 - x0) / (y1 - y0))
    return out


t = np.linspace(0, 2 * math.pi, 240, endpoint=False)
A = np.stack([1.75 + 1.25 * np.cos(t), 1.25 + 0.95 * np.sin(t) + 0.1 * np.cos(2 * t)], axis=1)
B = blob(1.15, 1.3, 1.0, 0.0, 0.10, 0.4)
PRE = [blob(3.02, 1.62, 1.25, 0.5, 0.08, 1.0), blob(4.55, 0.72, 1.5, -0.3, 0.06, 0.0), blob(6.05, 1.65, 1.1, 1.2, 0.12, 2.0)]
SETS = [B] + PRE
assert all(abs(area(p) - AREA) < 1e-9 for p in SETS)
for m, p in enumerate(SETS):
    assert all(not inside(p, q).any() for k, q in enumerate(SETS) if k != m)
assert inside(B, A).all() and 0 < inside(PRE[0], A).sum() < 240
assert len(SETS) * AREA < 7 * 2.5


@figure("n16-prc-poincare", size=(FULL * 0.9, 1.9), alt=ALT)
def poincare(c):
    c.polygon([(0, 0), (7, 0), (7, 2.5), (0, 2.5)], color="ink", width=0.8)
    c.polygon(A, fill="white", color="ink", width=0.8)
    for p in SETS:
        c.polygon(p, fill=tint("accent", 0.7), color="accent", width=0.9)
    c.label((1.15, 1.3), "B", pos="center")
    for m, (x, y) in enumerate(((3.02, 1.62), (4.55, 0.72), (6.05, 1.65)), 1):
        c.label((x, y), rf"T^{{-{m}}}B", pos="center", size="scriptsize")
    for p, q in (((2.62, 1.52), (1.56, 1.34)), ((4.1, 0.94), (3.32, 1.36)), ((5.68, 1.44), (5.02, 0.86))):
        c.arrow(p, q, color="muted", width=0.6)
    c.label((2.0, 0.62), "A", pos="center")
    c.label((6.85, 0.12), "X", pos="above left", gap=1)
