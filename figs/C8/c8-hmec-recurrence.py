"""C8, Chapter 7, fig:hmec-recurrence. Images of a disk in the square torus under two maps that keep area.

(a) The translation by (sqrt 2 - 1, sqrt 3 - 1). The program asserts that the images 1 to 33 of the disk of radius
0.07 do not meet it and that the image 34 does. (b) The map (x, y) -> (2x + y, x + y) of determinant 1, with the images
1 and 2. The program asserts that the images have the area of the disk.
"""

import math

import numpy as np
from hmeckit import area

from mhb.figlib import figure, style

R = 0.07
X0 = np.array([0.40, 0.45])
STEP = np.array([math.sqrt(2) - 1, math.sqrt(3) - 1])


def torus_distance(u):
    return float(np.hypot(*(u - np.round(u))))


first = next(k for k in range(1, 99) if torus_distance(k * STEP) < 2 * R)
assert first == 34 and first <= 1 / (math.pi * R * R) < 65
M = np.array([[2, 1], [1, 1]])
assert round(np.linalg.det(M)) == 1
S = np.linspace(0, 2 * math.pi, 360, endpoint=False)
RING = np.array([np.cos(S), np.sin(S)]).T * R
Y0 = np.array([0.30, 0.62])


def clip(poly, box):
    """The part of a convex polygon in the box (Sutherland and Hodgman)."""
    x0, x1, y0, y1 = box
    for ax, val, sg in ((0, x0, 1), (0, x1, -1), (1, y0, 1), (1, y1, -1)):
        out = []
        for a, b in zip(poly, poly[1:] + poly[:1]):
            da, db = sg * (a[ax] - val), sg * (b[ax] - val)
            if da >= 0:
                out.append(a)
            if da * db < 0:
                s = da / (da - db)
                out.append(tuple(a[j] + s * (b[j] - a[j]) for j in (0, 1)))
        poly = out
        if not poly:
            return []
    return poly


def pieces(poly):
    """The pieces of a convex region of the plane in the unit square, after a translation by integers."""
    lo, hi = np.floor(poly.min(0)).astype(int), np.floor(poly.max(0)).astype(int)
    out = []
    for i in range(lo[0], hi[0] + 1):
        for j in range(lo[1], hi[1] + 1):
            q = clip([(x - i, y - j) for x, y in poly], (0, 1, 0, 1))
            if len(q) > 2:
                out.append(q)
    return out


def frame(c):
    c.view(-0.02, 1.02, -0.02, 1.02)
    c.path([(0, 0), (1, 0), (1, 1), (0, 1)], closed=True, color="ink", width=style.VECTOR)


ALT = ("Two unit squares. In the first one, many equal small disks lie apart from each other, some cut by the sides. "
       "Two of them overlap: a disk with the number 0 and a dark one with the number 34. In the second one, a disk "
       "with the number 0, and its images 1 and 2, which are longer and longer thin ellipses, cut by the sides.")


@figure("c8-hmec-recurrence", size=(5.2, 2.6), panels=2, alt=ALT)
def returns(a, b):
    frame(a)
    tot = 0.0
    for k in range(35):
        for q in pieces(X0 + k * STEP + RING):
            tot += abs(area(q))
            kk = {0: 0.72, 34: 0.35}.get(k)
            if kk:
                a.region(q, k=kk, edge="accent", width=style.VECTOR)
            else:
                a.region(q, color="muted", k=0.86, edge="muted", width=style.CONSTR)
    assert abs(tot - 35 * area(RING)) < 1e-9
    a.label(tuple(X0), "0", pos="center", size="footnotesize")
    c34 = (X0 + 34 * STEP) % 1
    a.label(tuple(c34), "34", pos="center", size="footnotesize")
    frame(b)
    z = Y0 + RING
    for n in range(3):
        ps = pieces(z)
        assert abs(sum(abs(area(q)) for q in ps) - area(RING)) < 1e-9
        for q in ps:
            b.region(q, k=(0.72, 0.5, 0.86)[n], edge="accent", width=style.VECTOR)
        if n < 2:
            big = max(ps, key=lambda q: abs(area(q)))
            b.label(tuple(np.mean(big, axis=0)), str(n), pos="center", size="footnotesize")
        z = z @ M.T
    b.label((0.55, 0.16), "2", pos="center", size="footnotesize")
