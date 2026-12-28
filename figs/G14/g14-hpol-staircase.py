"""G14, Chapter 9, fig:hpol-staircase. The standard monomials of (xz, xw, yw), the limit of the twisted cubic.

Left: all monomials of degree 4 as lattice points of a tetrahedron. Right: the standard monomials for m = 1, ..., 4.
"""

from itertools import product

import numpy as np

from mhb.figlib import FULL, figure

CORNER = np.array([(0.0, 0.0), (2.15, -1.0), (4.6, 0.35), (1.95, 3.1)])      # x, y, z, w on the page
PATH = ((0, 1), (1, 2), (2, 3))


def monomials(m):
    return [e for e in product(range(m + 1), repeat=4) if sum(e) == m]


def standard(e):
    x, y, z, w = e
    return not (x and z or x and w or y and w)


for m in range(1, 7):
    good = [e for e in monomials(m) if standard(e)]
    edges = {tuple(m - i if n == a else i if n == b else 0 for n in range(4)) for a, b in PATH for i in range(m + 1)}
    assert set(good) == edges and len(good) == 3 * m + 1
assert len(monomials(4)) == 35 and sum(map(standard, monomials(4))) == 13

ALT = ("Left: a tetrahedron with the corners x, y, z, w and 35 lattice points. The 13 points on the three edges from x to y, "
       "from y to z and from z to w are large and colored, the other 22 are small and grey. Right: four paths of three "
       "edges from x over y and z to w. For m = 1, 2, 3, 4 they carry 4, 7, 10 and 13 points.")


@figure("g14-hpol-staircase", size=(FULL, 2.9), alt=ALT)
def staircase(c):
    for i in range(4):
        for j in range(i):
            on = (j, i) in PATH
            c.segment(tuple(CORNER[i]), tuple(CORNER[j]), color="series1" if on else "muted", width=1.6 if on else 0.6,
                      dash="dashed" if (j, i) == (0, 2) else "solid")
    for e in monomials(4):
        p = tuple(np.array(e) @ CORNER / 4)
        if standard(e):
            c.point(p, color="series1", r=2.9)
        else:
            c.point(p, color="muted", r=1.2)
    for p, name, pos in zip(CORNER, "xyzw", ("left", "below", "right", "above")):
        c.label(tuple(p), name, pos=pos, gap=5)
    for m in range(1, 5):
        base = np.array([7.6, 2.75 - 1.22 * (m - 1)])
        path = [base + (1.35 * i, 0.5 * (i % 2)) for i in range(4)]
        c.polyline([tuple(p) for p in path], color="series1", width=1.2)
        dots = {tuple(np.round(path[a] + (path[b] - path[a]) * i / m, 9)) for a, b in PATH for i in range(m + 1)}
        assert len(dots) == 3 * m + 1
        for p in sorted(dots):
            c.point(p, color="series1", r=2.5)
        c.label(tuple(base + (-0.35, 0.25)), f"m = {m}", pos="left", size="small")
        c.label(tuple(path[3] + (0.35, -0.25)), str(3 * m + 1), pos="right", size="small", color="series1")
    for i, name in enumerate("xyzw"):
        c.label((7.6 + 1.35 * i, 2.75 + 0.5 * (i % 2)), name, pos="above", size="footnotesize", gap=5)
