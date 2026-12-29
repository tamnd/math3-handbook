"""C17, Chapter 7, fig:lpcx-half-ellipsoid. Three steps of the ellipsoid method on a triangle.

P is the triangle x_1 >= 1, x_2 >= 1, x_1 + x_2 <= 4, with the corners (1, 1), (3, 1) and (1, 3). The method starts
with E_0 = B(0, 8), so z_0 = 0 and Q_0 = 64 I. At each step it takes the first row a^T x <= beta that the center
violates, puts b = Q a / sqrt(a^T Q a), z' = z - b/3 and Q' = (4/3)(Q - (2/3) b b^T). The program checks the numbers
of the text: z_1 = (8/3, 0), Q_1 = diag(256/9, 256/3), z_2 = (8/3, 16/(3 sqrt 3)), Q_2 = (1024/27) I, z_3 = (1.215,
1.628) in P, the entries 8192/243 and -4096/243 of Q_3, and sqrt(det Q_k) = 64, 49.27, 37.93, 29.20. It checks that
each E_{k+1} contains the half of E_k on the side of the cut, at 720 points of the boundary of that half, and that
P lies in each E_k.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

ROWS = [(np.array([-1.0, 0.0]), -1.0), (np.array([0.0, -1.0]), -1.0), (np.array([1.0, 1.0]), 4.0)]
TRI = [(1, 1), (3, 1), (1, 3)]


def inside(z, Q, x, tol=1e-9):
    d = np.asarray(x, float) - z
    return d @ np.linalg.solve(Q, d) <= 1 + tol


def boundary(z, Q, n=240):
    L = np.linalg.cholesky(Q)
    t = np.linspace(0, 2 * math.pi, n, endpoint=False)
    return [tuple(z + L @ np.array([math.cos(s), math.sin(s)])) for s in t]


Z, QS, CUTS = [np.zeros(2)], [64.0 * np.eye(2)], []
while True:
    z, Q = Z[-1], QS[-1]
    bad = [(a, beta) for a, beta in ROWS if a @ z > beta + 1e-12]
    if not bad:
        break
    a, beta = bad[0]
    b = Q @ a / math.sqrt(a @ Q @ a)
    Z.append(z - b / 3)
    QS.append(4 / 3 * (Q - 2 / 3 * np.outer(b, b)))
    CUTS.append(a)
assert len(Z) == 4
assert np.allclose(Z[1], [8 / 3, 0]) and np.allclose(QS[1], np.diag([256 / 9, 256 / 3]))
assert np.allclose(Z[2], [8 / 3, 16 / (3 * math.sqrt(3))]) and np.allclose(QS[2], 1024 / 27 * np.eye(2))
assert np.allclose(Z[3], [1.2151, 1.6277], atol=1e-4)
assert np.allclose(QS[3], [[8192 / 243, -4096 / 243], [-4096 / 243, 8192 / 243]])
assert np.allclose([math.sqrt(np.linalg.det(Q)) for Q in QS], [64, 49.27, 37.93, 29.20], atol=5e-3)
for k, a in enumerate(CUTS):
    z, Q = Z[k], QS[k]
    half = [p for p in boundary(z, Q, 720) if a @ (np.array(p) - z) <= 0]
    assert all(inside(Z[k + 1], QS[k + 1], p) for p in half)
for z, Q in zip(Z, QS):
    assert all(inside(z, Q, p) for p in TRI)
assert all(a @ Z[3] <= beta for a, beta in ROWS)
for (x, y), lab in (((6.5, 8.6), 1), ((7.4, -7.6), 1), ((7.6, 8.0), 2), ((-3.6, 7.6), 3)):
    assert not inside(Z[lab], QS[lab], (x, y), tol=0.1)   # each label lies outside its ellipse
HALF0 = [(8 * math.cos(t), 8 * math.sin(t)) for t in np.linspace(-math.pi / 2, math.pi / 2, 121)]
assert all(CUTS[0] @ (np.array(p) - Z[0]) <= 1e-12 for p in HALF0)

ALT = ("Two panels at one scale. Left: a large circle of radius 8 about the origin, the vertical cut through its "
       "center, the shaded right half disk that contains the small triangle P, and the first ellipse, which is tall "
       "and passes around that half disk. Right: the first, second and third ellipses, each smaller than the one "
       "before, with their centers z_1, z_2, z_3; the last center lies in the triangle P.")


@figure("c17-lpcx-half-ellipsoid", size=(FULL, 2.9), panels=2, alt=ALT)
def half_ellipsoid(left, right):
    left.view(-8.8, 8.8, -10, 10)
    left.region(HALF0, color="accent")
    left.circle((0, 0), 8, color="ink", width=0.8)
    left.segment((0, -9.3), (0, 9.3), color="muted", width=0.5, dash="dashed")
    left.curve(boundary(Z[1], QS[1]), closed=True)
    left.region(TRI, color="ink", k=0.75, edge="ink", width=0.6)
    left.point(tuple(Z[0]), r=1.4)
    left.label(tuple(Z[0]), "z_0", pos="left", gap=3)
    left.point(tuple(Z[1]), color="accent", r=1.4)
    left.label(tuple(Z[1]), "z_1", pos="below right", gap=3)
    left.label((-5.6, 6.6), "E_0", pos="center")
    left.label((6.5, 8.6), "E_1", pos="center", color="accent")
    left.caption = r"$E_0$, the cut and $E_1$"
    right.view(-5.0, 9.2, -10, 10)
    styles = [("muted", "dashed"), ("ink", "solid"), ("accent", "solid")]
    for (col, dash), z, Q in zip(styles, Z[1:], QS[1:]):
        right.curve(boundary(z, Q), color=col, width=0.9 if col != "accent" else 1.2, dash=dash, closed=True)
    right.region(TRI, color="ink", k=0.75, edge="ink", width=0.6)
    for k, pos in zip((1, 2, 3), ("below", "right", "left")):
        right.point(tuple(Z[k]), r=1.4, color="accent" if k == 3 else "ink")
        right.label(tuple(Z[k]), f"z_{k}", pos=pos, gap=3, color="accent" if k == 3 else "ink")
    right.label((7.4, -7.6), "E_1", pos="center", color="muted")
    right.label((7.6, 8.0), "E_2", pos="center")
    right.label((-3.6, 7.6), "E_3", pos="center", color="accent")
    right.caption = r"$E_1$, $E_2$, $E_3$ and $P$"
