"""N20, Chapter 11, fig:mnsr-calibration. The normal field of a graph and the boundary of a competitor.

The picture is the plane y = 0 for the surface of Scherk, where u = log cos x and u_y = 0, so the normal of the
surface lies in the plane. The program checks the normal, its length 1, the divergence 0 of the field in space, and
that the competitor differs only in the middle.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

X0, H = 1.12, 0.62


def u(x):
    return math.log(math.cos(x))


def field(x, y=0.0):
    p, q = -math.tan(x), math.tan(y)
    return np.array([-p, -q, 1]) / math.sqrt(1 + p * p + q * q)


for x in (-0.9, 0.2, 0.7):
    n, d = field(x), 1e-5
    assert math.isclose(np.linalg.norm(n), 1) and n[1] == 0
    assert abs(n[0] + n[2] * (u(x + d) - u(x - d)) / (2 * d)) < 1e-8
    div = (field(x + d) - field(x - d))[0] / (2 * d) + (field(x, d) - field(x, -d))[1] / (2 * d)
    assert abs(div) < 1e-8


def rival(x):
    return u(x) + (0.42 * math.cos(math.pi * x / 1.3) ** 2 if abs(x) < 0.65 else 0)


assert rival(0.65) == u(0.65) and rival(0) > u(0) + 0.4
ALT = ("A curve in the shape of a flat hill with the region E below it shaded. Short arrows stand on the curve at "
       "right angles. Arrows with the same directions stand above and below them in the same columns. In the middle "
       "column they point up, and they lean outwards to the sides. A dashed curve leaves the hill, rises above it in "
       "the middle and comes back.")


@figure("n20-mnsr-calibration", size=(FULL * 0.9, 2.6), alt=ALT)
def draw(c):
    xs = np.linspace(-X0, X0, 121)
    low = u(X0) - H - 0.12
    c.view(-X0 - 0.3, X0 + 0.3, low, 0.9)
    c.region([(x, u(x)) for x in xs] + [(X0, low), (-X0, low)], color="accent", k=0.88)
    for k in (-1, 0, 1):
        for x in np.linspace(-0.96, 0.96, 9):
            p = np.array([x, u(x) + k * H])
            if p[1] > low + 0.05:
                v = field(x)[[0, 2]] * 0.2
                c.arrow(p, p + v, color="ink" if k == 0 else "muted", width=0.9 if k == 0 else 0.6)
    c.path([(x, u(x)) for x in xs], color="accent", width=1.5)
    c.path([(x, rival(x)) for x in np.linspace(-0.65, 0.65, 81)], color="ink", width=1.2, dash="dashed")
    c.label((X0, u(X0)), "t = u(z)", pos="above right", gap=1, color="accent")
    c.label((0.5, low + 0.12), "E", pos="center")
