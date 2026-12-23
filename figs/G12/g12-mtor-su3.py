"""G12, Chapter 8, fig:mtor-su3.

The plane of the angles of SU(3) with the sum 0. Left: the hexagon that the six images of the triangle T/W form. Right:
the triangle with its corners.

The program checks the corners, that the area of the hexagon is the area of a cell of the lattice 2 pi X_*(T), that no
two inner points of the hexagon differ by a vector of the lattice, and that random matrices of SU(3) have one point in
the triangle.
"""

import math

import numpy as np

from _mtor import PERM, flat
from mhb.figlib import FULL, figure, tint

W = np.exp(2j * math.pi / 3)
C = 2 * math.pi / 3 * np.array([[0, 0, 0], [1, 1, -2], [2, -1, -1]])
for k in range(3):
    assert np.allclose(np.exp(1j * C[k]), W ** k)
M = C.mean(axis=0)
assert np.allclose(np.exp(1j * M), [W, 1, W ** 2]) and abs(np.exp(1j * M).sum()) < 1e-12


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


L = 2 * math.pi * flat([[1, -1, 0], [0, 1, -1]])
tri = flat(C)
area = abs(cross(tri[1], tri[2])) / 2
assert np.isclose(6 * area, abs(cross(L[0], L[1])))


def alcove(t, eps=0.0):
    return t[0] >= t[1] - eps and t[1] >= t[2] - eps and t[2] >= t[0] - 2 * math.pi - eps


rng = np.random.default_rng(8)
for _ in range(300):
    a = np.sort(rng.uniform(0, 2 * math.pi, 3))
    a[2] = 2 * math.pi * 2 - a[0] - a[1]
    hits = 0
    for p in PERM:
        for i in range(-4, 5):
            for j in range(-4, 5):
                hits += alcove(a[p] + 2 * math.pi * np.array([i, j, -2 - i - j]))
    assert hits == 1                       # the angles have the sum 4 pi, and the shift takes it to 0
    # the hexagon is the set of the points nearer to 0 than to the other points of the lattice
    s = np.sort(a[[0, 1, 2]])[::-1]
    v = rng.dirichlet([1, 1, 1]) @ C
    q = flat(v[PERM[rng.integers(6)]])
    for i in range(-2, 3):
        for j in range(-2, 3):
            assert (i, j) == (0, 0) or np.linalg.norm(q) < np.linalg.norm(q - i * L[0] - j * L[1])
HEX = [flat(C[k][p]) for k in (1, 2) for p in PERM]
ALT = ("Left: a regular hexagon cut into six triangles, one of them shaded. Right: the shaded triangle, with the corners "
       "I, omega I and omega squared I and a dot in the middle.")


@figure("g12-mtor-su3", size=(0.95 * FULL, 2.9), panels=2, share=False, alt=ALT)
def picture(l, r):
    pts = {tuple(np.round(p, 9)) for p in HEX}
    pts = sorted(pts, key=lambda p: math.atan2(p[1], p[0]))
    assert len(pts) == 6
    l.path(tri, closed=True, color=None, fill=tint("accent", 0.6), layer=1)
    l.path(pts, closed=True, color="ink", width=0.9)
    for p in pts:
        l.path([(0, 0), p], color="ink", width=0.6)
    l.point((0, 0), r=1.8)
    l.label((0, 0), "0", pos="below", gap=7)
    r.path(tri, closed=True, color="ink", width=0.9, fill=tint("accent", 0.8))
    for p, name, pos in zip(tri, ("I", r"\omega I", r"\omega^2 I"), ("below left", "above", "right")):
        r.point(p, r=1.8)
        r.label(p, name, pos=pos, gap=4)
    m = flat(M)
    r.point(m, color="accent", r=2.0)
    r.label(m, r"(\omega, 1, \omega^2)", pos="below", gap=4, size="footnotesize")
    r.label((tri[0] + tri[1]) / 2, r"\theta_1 = \theta_2", pos="left", gap=4, size="footnotesize")
    r.label((tri[0] + tri[2]) / 2, r"\theta_2 = \theta_3", pos="below right", gap=3, size="footnotesize")
    r.label((tri[1] + tri[2]) / 2, r"\theta_1 = \theta_3 + 2\pi", pos="above right", gap=3, size="footnotesize")
    l.caption, r.caption = "a copy of $T$, up to the boundary", "the space $T/W$"
