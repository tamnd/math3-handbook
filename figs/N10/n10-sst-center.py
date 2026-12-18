"""N10, Chapter 4, fig:sst-center. A centre and two perturbations into spirals.

The system x' = -y + eps x, y' = x + eps y reads r' = eps r, theta' = 1 in polar coordinates, so its solutions are
r = r0 exp(eps t), theta = theta0 + t. For eps = 0 every orbit other than 0 is a circle; for eps = -0.1 every orbit
spirals into 0 and for eps = 0.1 out of it, and there is no closed orbit (prop:sst-center). The program checks the
polar solution against RK4 for each eps, and draws the circles r = 0.3, 0.6, 0.9 and spirals over four turns.
"""

import math

from mhb.figlib import FULL, figure, style

EPS = (-0.1, 0.0, 0.1)


def field(p, eps):
    x, y = p
    return (-y + eps * x, x + eps * y)


def rk4(p, eps, h, n):
    for _ in range(n):
        x, y = p
        k1 = field(p, eps)
        k2 = field((x + h / 2 * k1[0], y + h / 2 * k1[1]), eps)
        k3 = field((x + h / 2 * k2[0], y + h / 2 * k2[1]), eps)
        k4 = field((x + h * k3[0], y + h * k3[1]), eps)
        p = (x + h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]), y + h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]))
    return p


def exact(r0, th0, t, eps):
    r = r0 * math.exp(eps * t)
    return (r * math.cos(th0 + t), r * math.sin(th0 + t))


for eps in EPS:
    q = rk4((0.5, 0.0), eps, 0.001, 10000)
    e = exact(0.5, 0.0, 10.0, eps)
    assert abs(q[0] - e[0]) < 1e-9 and abs(q[1] - e[1]) < 1e-9


def spiral(r0, th0, eps, turns):
    return [exact(r0, th0, 2 * math.pi * turns * k / 400, eps) for k in range(401)]


CURVES = {
    -0.1: [spiral(1.0, 0.0, -0.1, 4), spiral(1.0, math.pi, -0.1, 4)],
    0.0: [spiral(r, 0.0, 0.0, 1) for r in (0.3, 0.6, 0.9)],
    0.1: [spiral(math.exp(-0.8 * math.pi), 0.0, 0.1, 4), spiral(math.exp(-0.8 * math.pi), math.pi, 0.1, 4)],
}
for c in CURVES[-0.1] + CURVES[0.1]:
    assert max(math.hypot(*p) for p in c) <= 1.0 + 1e-12

ALT = ("Three phase portraits. In the middle, for epsilon zero, concentric circles around the origin. On the left, "
       "for epsilon negative, two curves spiral anticlockwise from the outside into the origin. On the right, for "
       "epsilon positive, two curves spiral anticlockwise from near the origin outwards.")


@figure("n10-sst-center", size=(FULL, 1.9), panels=3, share=False, alt=ALT)
def center(a, b, c):
    for cv, eps in zip((a, b, c), EPS):
        cv.view(-1.1, 1.1, -1.1, 1.1)
        cv.axes(-1.05, 1.05, -1.05, 1.05, xticks=(), yticks=(), zero="", xlabel="", ylabel="", over=0.05)
        for s in CURVES[eps]:
            cv.path(s, color="accent", width=style.VECTOR)
            k = 60 if eps != 0 else 50
            p, q = s[k], s[k + 3]
            cv.arrow(p, (p[0] + 2 * (q[0] - p[0]), p[1] + 2 * (q[1] - p[1])), color="accent", width=style.VECTOR)
        cv.point((0, 0), r=1.4)
    a.caption = r"$\varepsilon = -0.1$"
    b.caption = r"$\varepsilon = 0$"
    c.caption = r"$\varepsilon = 0.1$"
