"""G16, Chapter 3, fig:hflw-levels. Two functions with the common level |z| = 1 and their fields on it.

(a) H = |z|^2/2. (b) K = (H - 1/2)(1 + q/2). The levels are orbits, computed with Runge-Kutta steps. The program
asserts that K is constant on them and that X_K = (1 + q/2) X_H on the circle.
"""

import math

import numpy as np

from mhb.figlib import figure, style

R = 1.75
VALUES = (-0.4, -0.2, 0.1, 0.35, 0.7)


def H(q, p):
    return (q * q + p * p) / 2 - 0.5


def K(q, p):
    return H(q, p) * (1 + q / 2)


def XH(z):
    return np.array([z[1], -z[0]])


def XK(z):
    q, p = z
    return np.array([p * (1 + q / 2), -q * (1 + q / 2) - H(q, p) / 2])


def orbit(X, z, sign):
    out, d, turn = [np.array(z, float)], 0.01 * sign, 0.0
    for _ in range(6000):
        z = out[-1]
        a = X(z)
        b = X(z + d * a / 2)
        c = X(z + d * b / 2)
        w = z + d * (a + 2 * b + 2 * c + X(z + d * c)) / 6
        out.append(w)
        o = np.array([0.2, 0.0])
        turn += math.atan2((z - o)[0] * (w - o)[1] - (z - o)[1] * (w - o)[0], (z - o) @ (w - o))
        if abs(turn) >= 2 * math.pi or max(abs(w)) > 1.02 * R:
            break
    return out


def level(F, X, k):
    a, b = 0.2153, 1.8                                # F(q, 0) grows between these points
    for _ in range(60):
        m = (a + b) / 2
        a, b = (m, b) if F(m, 0.0) < k else (a, m)
    one = orbit(X, (a, 0.0), 1)
    if max(abs(one[-1])) <= 1.02 * R:
        pts = one
    else:
        pts = orbit(X, (a, 0.0), -1)[::-1] + one[1:]
    pts = [p for p in pts if max(abs(p)) <= 1.02 * R]
    assert np.allclose([F(*p) for p in pts], k, atol=1e-6)
    return pts[::3] + [pts[-1]]


for t in np.arange(24) * math.pi / 12:
    z = np.array([math.cos(t), math.sin(t)])
    assert np.allclose(XK(z), (1 + z[0] / 2) * XH(z), atol=1e-12)
    e = 1e-6
    assert np.allclose(XK(z), [(K(z[0], z[1] + e) - K(z[0], z[1] - e)) / (2 * e),
                               -(K(z[0] + e, z[1]) - K(z[0] - e, z[1])) / (2 * e)], atol=1e-8)

ALT = ("Two panels, each with the same thick black circle, thin gray curves and twelve blue arrows that start on the "
       "circle and point clockwise along it. Left, the thin curves are circles with the same center, and the arrows "
       "are equally long. Right, the thin curves are not circles, and the outer two leave the panel at the left. The "
       "arrows are long on the right side and short on the left side.")


@figure("g16-hflw-levels", size=(4.8, 2.6), panels=2, alt=ALT)
def levels(a, b):
    for c, F, X, name in ((a, H, XH, "$H$ and $X_H$"), (b, K, XK, "$K$ and $X_K$")):
        c.view(-R, R, -R, R)
        for k in VALUES:
            c.path(level(F, X, k), color="muted", width=0.6)
        c.circle((0, 0), 1, color="ink", width=1.4)
        for t in np.arange(12) * math.pi / 6:
            z = np.array([math.cos(t), math.sin(t)])
            c.arrow(z, z + 0.42 * X(z), color="series1", width=1.1)
        c.caption = name
