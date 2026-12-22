"""G7, Chapter 2, fig:pvar-two-quadrics. Two quadrics through the twisted cubic, and the extra line in which they meet.

In the piece x0 = 1 the surfaces are the cylinder x2 = x1^2 and the cone x1 x3 = x2^2. With u = x1 + x3 and v = x1 - x3
the cone is u^2 = v^2 + 4 x2^2, so it is drawn with ellipses for |u| <= 2. The program checks that the points (t, t^2,
t^3) and the points (0, 0, s) lie on both surfaces, and that a common point is always of one of these two kinds.
"""

import numpy as np

from mhb.figlib import figure, style

t = np.linspace(-1, 1, 81)
CUBIC = np.c_[t, t ** 2, t ** 3]
LINE = np.array([(0.0, 0.0, s) for s in (-2.0, 0.0, 2.0)])
for P in (CUBIC, LINE):
    x1, x2, x3 = P.T
    assert np.allclose(x2, x1 ** 2) and np.allclose(x1 * x3, x2 ** 2)
# A common point has x1 x3 = x1^4, so x1 = 0, and then x2 = 0, or x3 = x1^3.
for x1 in np.linspace(-1.5, 1.5, 31):
    for x3 in np.linspace(-2, 2, 41):
        if abs(x1 * x3 - x1 ** 4) < 1e-12:
            assert abs(x1) < 1e-9 or abs(x3 - x1 ** 3) < 1e-9

M = 40
A = np.linspace(0, 2 * np.pi, M + 1)
RIM = np.c_[1 + np.cos(A), np.sin(A), 1 - np.cos(A)]       # u = 2, v = 2 cos a, x2 = sin a
assert np.allclose(RIM[:, 0] * RIM[:, 2], RIM[:, 1] ** 2) and np.allclose(RIM[:, 0] + RIM[:, 2], 2)
X = np.linspace(-1.15, 1.15, 17)
Z = 2.0

ALT = ("A vertical sheet bent like a parabola, and a double cone with its vertex on the sheet at the origin 0. The "
       "surfaces meet in a thick curve, the twisted cubic, that runs from one half of the cone through 0 to the other "
       "half, and in a vertical straight line through 0.")


@figure("g7-pvar-two-quadrics", size=(3.8, 3.1), view=(74, 20), alt=ALT)
def quadrics(cv):
    for a, b in zip(X, X[1:]):
        cv.polygon3([(a, a * a, -Z), (b, b * b, -Z), (b, b * b, Z), (a, a * a, Z)], fill="muted", k=0.7,
                    opacity=0.6, edge=None)
        for z in (-Z, Z):
            cv.segment3((a, a * a, z), (b, b * b, z), color="ink", width=style.CTRL)
    for a in (X[0], X[-1]):
        cv.segment3((a, a * a, -Z), (a, a * a, Z), color="ink", width=style.CTRL)
    for s in (1, -1):
        for i in range(M):
            cv.polygon3([(0, 0, 0), s * RIM[i], s * RIM[i + 1]], fill="accent", k=0.7, opacity=0.6, edge=None)
            cv.segment3(s * RIM[i], s * RIM[i + 1], color="ink", width=style.CTRL)
            if i % 4 == 0 and 2 * i != M:      # i = M/2 is the vertical line
                cv.segment3((0, 0, 0), s * RIM[i], color="muted", width=0.3)
    near = 0.06 * cv.camera.eye        # the two curves lie on the surfaces, so they are drawn slightly nearer
    for p, q in zip(CUBIC, CUBIC[1:]):
        cv.segment3(p + near, q + near, color="accent", width=1.8)
    cv.segment3(LINE[0] + near, LINE[-1] + near, color="ink", width=style.CURVE)
    cv.point((0, 0, 0), "0", pos="below left")
