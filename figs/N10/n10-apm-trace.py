"""N10, Chapter 12, fig:apm-trace. Orbits of three linear maps of determinant 1: the derivatives of the standard map
at its fixed points.

(a) M = [[0, 1], [-1, 1]], the derivative at (pi, 0) for K = 1, of trace 1: elliptic; the orbits lie on the ellipses
x^2 - xy + y^2 = c. (b) M = [[1, 1], [0, 1]], the derivative for K = 0, of trace 2: parabolic; the orbits move along
the lines y = c. (c) M = [[2, 1], [1, 1]], the derivative at (0, 0) for K = 1, of trace 3: hyperbolic; the orbits lie
on the hyperbolas x^2 - xy - y^2 = c, and the dashed lines are the eigenvectors, with the eigenvalues
(3 +- sqrt 5)/2. The program checks that each map has determinant 1, that each quadratic form is kept by its map, and
that the eigenvalues in (a) are e^(+-i pi/3), of modulus 1.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure, style

MS = [np.array([[0, 1], [-1, 1]]), np.array([[1, 1], [0, 1]]), np.array([[2, 1], [1, 1]])]
QS = [lambda x, y: x * x - x * y + y * y, lambda x, y: y, lambda x, y: x * x - x * y - y * y]
for M, Q in zip(MS, QS):
    assert round(np.linalg.det(M)) == 1
    for x, y in ((0.3, 0.7), (-1.1, 0.4)):
        u, v = M @ (x, y)
        assert abs(Q(u, v) - Q(x, y)) < 1e-12
EV = np.linalg.eigvals(MS[0])
assert all(abs(abs(e) - 1) < 1e-12 for e in EV)
assert min(abs(e - cmath.exp(1j * math.pi / 3)) for e in EV) < 1e-12
G = (1 + math.sqrt(5)) / 2

ALT = ("Three panels. (a) Three nested ellipses tilted along the diagonal through the origin, with accent dots that "
       "hop around each ellipse, six steps to a turn. (b) Horizontal lines; on each, dots step to the right above "
       "the axis and to the left below it, with longer steps farther from the axis. (c) Two dashed lines through "
       "the origin and hyperbolas between them; accent dots run in along one dashed direction and out along the "
       "other.")

R = 1.6


def orbit(M, p, n):
    out = [np.array(p, float)]
    for _ in range(n):
        out.append(M @ out[-1])
    return out


def frame(c):
    c.view(-R - 0.1, R + 0.1, -R - 0.1, R + 0.1)
    c.path([(-R, 0), (R, 0)], color="muted", width=style.AXIS)
    c.path([(0, -R), (0, R)], color="muted", width=style.AXIS)


def dots(c, pts):
    for k, p in enumerate(pts):
        if max(abs(p)) < R:
            c.point(tuple(p), color="accent", r=1.5 if k else 2.0, hollow=(k == 0))


@figure("n10-apm-trace", size=(FULL, 1.95), panels=3, share=False, aspect="equal", alt=ALT)
def trace(a, b, c):
    frame(a)
    for s in (0.4, 0.8, 1.2):
        ts = np.linspace(0, 2 * math.pi, 200)
        # x^2 - xy + y^2 = s^2 in the eigenbasis of the form: x = u + v, y = u - v gives u^2 + 3 v^2
        a.path([(s * math.cos(t) + s * math.sin(t) / math.sqrt(3), s * math.cos(t) - s * math.sin(t) / math.sqrt(3))
                for t in ts], color="muted", width=style.CTRL)
        dots(a, orbit(MS[0], (s, s), 5))
    a.caption = r"$\operatorname{tr} M = 1$"
    frame(b)
    for y in (-1.2, -0.6, 0.6, 1.2):
        b.path([(-R, y), (R, y)], color="muted", width=style.CTRL)
        dots(b, orbit(MS[1], (-R + 0.05 if y > 0 else R - 0.05, y), 6))
    b.caption = r"$\operatorname{tr} M = 2$"
    frame(c)
    for e, d in ((G * G, (G, 1)), (1 / (G * G), (1, -G))):
        k = R / max(abs(d[0]), abs(d[1]))
        c.path([(-k * d[0], -k * d[1]), (k * d[0], k * d[1])], color="ink", width=style.CTRL, dash="dashed")
    for sgn in (1, -1):
        for q in (0.04, 0.12):
            # x^2 - xy - y^2 = +-q: in the eigenbasis (G, 1), (1, -G) the form is a multiple of u v
            ts = np.linspace(-3, 3, 200)
            pts = []
            for t in ts:
                u, v = math.exp(t), sgn * q / math.exp(t)
                pts.append((u * G + v, u - v * G))
            c.path([p for p in pts if max(abs(p[0]), abs(p[1])) < R + 0.05], color="muted", width=style.CTRL)
            c.path([(-p[0], -p[1]) for p in pts if max(abs(p[0]), abs(p[1])) < R + 0.05], color="muted",
                   width=style.CTRL)
    for u, v in ((0.04 / 0.8, 0.8), (-0.12 / 0.8, -0.8)):
        dots(c, orbit(MS[2], (u * G + v, u - v * G), 5))
    c.caption = r"$\operatorname{tr} M = 3$"
