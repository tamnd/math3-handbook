"""N2, Chapter 12, fig:li-flow-lines.

Flow lines of two fields. (a) The rotation field (-y, x): its flow lines are the circles (r cos(t + t0), r sin(t + t0)),
run counterclockwise. (b) The field (x, -y): its flow lines are (x0 e^t, y0 e^-t), parts of the hyperbolas xy = c, and
the half axes.

The method: the program solves gamma' = F(gamma) for both fields with a Runge-Kutta step of order 4 and checks the
numerical solution against the formulas.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def rk4(f, p, h, n):
    out = [np.array(p, float)]
    for _ in range(n):
        x = out[-1]
        k1 = f(x)
        k2 = f(x + h / 2 * k1)
        k3 = f(x + h / 2 * k2)
        k4 = f(x + h * k3)
        out.append(x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4))
    return np.array(out)


ROT = lambda p: np.array([-p[1], p[0]])
SAD = lambda p: np.array([p[0], -p[1]])
sol = rk4(ROT, (1.0, 0.0), 0.01, 100)
assert np.allclose(sol[-1], (math.cos(1.0), math.sin(1.0)), atol=1e-9)
sol = rk4(SAD, (0.5, 2.0), 0.01, 100)
assert np.allclose(sol[-1], (0.5 * math.e, 2.0 / math.e), atol=1e-8)
GRID = [(x, y) for x in np.arange(-2, 2.01, 0.5) for y in np.arange(-2, 2.01, 0.5)]
ALT = ("Two panels with grey arrows. (a) Four circles about the origin, each with an arrow head that shows the "
       "counterclockwise direction. (b) Hyperbolas in the four quadrants and the two axes; the arrow heads show "
       "motion in along the vertical axis and out along the horizontal axis.")


def arrows(c, f):
    for x, y in GRID:
        u, v = f(np.array([x, y]))
        if u * u + v * v > 1e-12:
            c.arrow((x, y), (x + 0.15 * u, y + 0.15 * v), color="light", width=0.5)


def head(c, pts, i):
    c.arrow(tuple(pts[i]), tuple(pts[i + 1]), color="accent", width=1.2)


@figure("n2-flow-lines", size=(FULL, 2.5), panels=2, alt=ALT)
def flow(a, b):
    for c in (a, b):
        c.view(-2.3, 2.3, -2.3, 2.3)
    arrows(a, ROT)
    for r in (0.5, 1.0, 1.5, 2.0):
        t = np.linspace(0, 2 * math.pi, 181)
        pts = np.stack([r * np.cos(t), r * np.sin(t)], axis=1)
        a.curve([tuple(p) for p in pts])
        head(a, pts, 45 + int(10 * r))
    a.point((0, 0), r=1.4, color="accent")
    a.caption = r"$\mathbf{F} = (-y, x)$"
    arrows(b, SAD)
    for sx in (1, -1):
        for sy in (1, -1):
            for cc in (0.25, 1.0, 2.0):
                t = np.linspace(math.log(cc / 2.3), math.log(2.3), 120)
                pts = np.stack([sx * np.exp(t), sy * cc * np.exp(-t)], axis=1)
                pts = pts[np.abs(pts[:, 1]) <= 2.3]
                b.curve([tuple(p) for p in pts])
                head(b, pts, len(pts) // 2)
    for s in (1, -1):
        b.curve([(0, s * 2.3), (0, s * 0.05)])
        b.arrow((0, s * 1.3), (0, s * 1.1), color="accent", width=1.2)
        b.curve([(s * 0.05, 0), (s * 2.3, 0)])
        b.arrow((s * 1.1, 0), (s * 1.3, 0), color="accent", width=1.2)
    b.point((0, 0), r=1.4, color="accent")
    b.caption = r"$\mathbf{F} = (x, -y)$"
