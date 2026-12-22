"""G7, Chapter 2, fig:pvar-opening. The cone x^2 + y^2 = z^2 with three planes: an ellipse, a parabola, a hyperbola.

Each curve comes from a formula in one parameter. The program checks that its points lie on the cone and on the plane,
and it finds the type of each section from the number of lines of the cone that are parallel to the plane.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

H = 1.8                       # the cone is drawn for |z| <= H
t = np.linspace(0, 1, 121)

# Left: z = 1 + 0.4 x. Then 0.84 (x - c)^2 + y^2 = r^2 with c = 0.4/0.84 and r^2 = 1 + 0.16/0.84.
c, r = 0.4 / 0.84, np.sqrt(1 + 0.16 / 0.84)
x, y = c + r / np.sqrt(0.84) * np.cos(2 * np.pi * t), r * np.sin(2 * np.pi * t)
ELLIPSE = [np.c_[x, y, 1 + 0.4 * x]]
# Middle: z = x + 0.8, parallel to the line x = z, y = 0 of the cone. Then y^2 = 1.6 x + 0.64.
y = np.sqrt(1.6 * (H - 0.8) + 0.64) * (2 * t - 1)
x = (y * y - 0.64) / 1.6
PARABOLA = [np.c_[x, y, x + 0.8]]
# Right: x = -0.6. Then z^2 - y^2 = 0.36, with two branches.
y = np.sqrt(H * H - 0.36) * (2 * t - 1)
HYPERBOLA = [np.c_[-0.6 + 0 * y, y, s * np.sqrt(0.36 + y * y)] for s in (1, -1)]

# (normal, value) of each plane, a rectangle in it, and the curve
PLANES = [
    ((-0.4, 0, 1), 1.0, [(-1.5, -1.45, 0.4), (1.95, -1.45, 1.78), (1.95, 1.45, 1.78), (-1.5, 1.45, 0.4)], ELLIPSE),
    ((-1, 0, 1), 0.8, [(-1.0, -1.75, -0.2), (1.1, -1.75, 1.9), (1.1, 1.75, 1.9), (-1.0, 1.75, -0.2)], PARABOLA),
    ((1, 0, 0), -0.6, [(-0.6, -1.9, -2.0), (-0.6, 1.9, -2.0), (-0.6, 1.9, 2.0), (-0.6, -1.9, 2.0)], HYPERBOLA),
]
for n, d, patch, curves in PLANES:
    assert np.allclose(np.array(patch) @ n, d)
    for C in curves:
        assert np.allclose(C @ np.array(n), d) and np.allclose(C[:, 0] ** 2 + C[:, 1] ** 2, C[:, 2] ** 2)

# The line (cos u, sin u, 1) of the cone is parallel to the plane n . x = d when n . (cos u, sin u, 1) = 0. The number
# of these lines is 0, 1, 2: it is 0, 1, 2 when |(n1, n2)| is less than, equal to, greater than |n3|.
assert [int(np.sign(np.hypot(n[0], n[1]) - abs(n[2]))) for n, *_ in PLANES] == [-1, 0, 1]

ALT = ("Three copies of a double cone with a vertical axis, each cut by a plane. On the left a slightly tilted plane "
       "cuts the upper half in an ellipse. In the middle a plane parallel to one line of the cone cuts it in a "
       "parabola. On the right a vertical plane cuts both halves in the two branches of a hyperbola.")
M = 48
# The drawn surface is 1 percent thinner than the cone, so that the curves lie just outside it.
U = np.array([(0.99 * np.cos(a), 0.99 * np.sin(a), 1.0) for a in np.linspace(0, 2 * np.pi, M + 1)])


@figure("g7-pvar-opening", size=(FULL, 2.35), panels=3, view=(-128, 20), alt=ALT)
def opening(cs):
    for cv, (n, d, patch, curves) in zip(cs, PLANES):
        cv.polygon3(patch, fill="accent", k=0.72, opacity=0.6, edge="accent", width=style.CONSTR)
        for s in (H, -H):
            for i in range(M):
                cv.polygon3([(0, 0, 0), s * U[i], s * U[i + 1]], fill="muted", k=0.72, opacity=0.55, edge=None)
                cv.segment3(s * U[i], s * U[i + 1], color="ink", width=style.CTRL)
                if i % 4 == 0:
                    cv.segment3((0, 0, 0), s * U[i], color="muted", width=0.25)
        for C in curves:
            for p, q in zip(C, C[1:]):
                cv.segment3(p, q, color="accent", width=1.4)
