"""N9, Chapter 9, fig:phj-strip. Characteristic strips of u_x u_y = u with u(0, y) = y^2.

The characteristic from (0, eta) is x = 2 eta (e^s - 1), y = (eta/2)(e^s + 1), z = eta^2 e^(2s), with the slope
p = ((eta/2) e^s, 2 eta e^s). The program checks p1 p2 = z, z = (x + 4y)^2/16, the characteristic system, and z' = p . x'.
The third axis is drawn with the factor 0.4.
"""

import math

from mhb.figlib import FULL, figure

ZS = 0.4


def strip(eta, s):
    e = math.exp(s)
    return (2 * eta * (e - 1), eta / 2 * (e + 1), eta * eta * e * e), (eta / 2 * e, 2 * eta * e)


def xyz(p):
    return (p[0], p[1], ZS * p[2])


ETAS = (0.6, 0.9, 1.2, 1.5)
S1 = 0.45
H = 1e-6
for eta in ETAS:
    for s in (0, 0.15, 0.3, 0.45):
        (x, y, z), p = strip(eta, s)
        assert abs(p[0] * p[1] - z) < 1e-12 and abs((x + 4 * y) ** 2 / 16 - z) < 1e-12
        a, b = strip(eta, s + H)[0], strip(eta, s - H)[0]
        d = [(q - r) / (2 * H) for q, r in zip(a, b)]
        assert abs(d[0] - p[1]) < 1e-7 and abs(d[1] - p[0]) < 1e-7 and abs(d[2] - 2 * z) < 1e-7
        assert abs(d[2] - p[0] * d[0] - p[1] * d[1]) < 1e-7


def tile(eta, s, along=0.11, across=0.12):
    """A small piece of the plane with the slope p through the point of the strip."""
    (x, y, z), p = strip(eta, s)
    n = math.hypot(*p)
    t, m = (p[1] / n, p[0] / n), (-p[0] / n, p[1] / n)
    out = []
    for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        dx, dy = i * along * t[0] + j * across * m[0], i * along * t[1] + j * across * m[1]
        out.append(xyz((x + dx, y + dy, z + p[0] * dx + p[1] * dy)))
    return out


ALT = ("Three axes x, y and z in space. A thick curve rises over the y axis. From four of its points thinner curves "
       "start to the right and rise. Each carries four small tilted pieces of planes, which are tangent to the curve.")


@figure("n9-phj-strip", size=(FULL * 0.8, 2.7), view=(-48, 18), alt=ALT)
def draw(c):
    c.arrow3((0, 0, 0), (2.3, 0, 0), color="muted", label="x", pos="right")
    c.arrow3((0, 0, 0), (0, 3.2, 0), color="muted", label="y", pos="right")
    c.arrow3((0, 0, 0), (0, 0, 1.6), color="muted", label="z", pos="above")
    for eta in reversed(ETAS):
        for s in (0, 0.15, 0.3, 0.45):
            q = tile(eta, s)
            c.polygon(q, fill="series1!25", color="series1", width=0.4)
        c.path([xyz(strip(eta, S1 * k / 40)[0]) for k in range(41)], color="series1", width=1.0)
    c.path([(0, y / 50, ZS * (y / 50) ** 2) for y in range(25, 76)], color="ink", width=1.6)
    for eta in ETAS:
        c.point(xyz(strip(eta, 0)[0]), color="ink", r=1.4)
