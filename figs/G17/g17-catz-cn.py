"""G17, Chapter 9, fig:catz-cn.

A triangle p, x, y in the disc model of the hyperbolic plane with the midpoint m of [x, y], and the plane triangle with
the same sides. The program computes the sides and the two medians and checks the CN inequality.
"""

import cmath
import math

from mhb.figlib import FULL, figure


def shift(z, v):
    return (v + z) / (1 + z.conjugate() * v)


def dist(z, w):
    return 2 * math.atanh(abs((w - z) / (1 - z.conjugate() * w)))


def along(z, w, t):
    u = (w - z) / (1 - z.conjugate() * w)
    return shift(z, math.tanh(t * math.atanh(abs(u))) * u / abs(u))


def geodesic(z, w, n=60):
    return [along(z, w, i / n) for i in range(n + 1)]


P, X, Y = 0.8 * cmath.exp(1.9j), 0.88 * cmath.exp(1j * math.radians(205)), 0.84 * cmath.exp(1j * math.radians(-30))
M = along(X, Y, 0.5)
PX, PY, XY, PM = dist(P, X), dist(P, Y), dist(X, Y), dist(P, M)
assert math.isclose(dist(X, M), dist(M, Y))
RIGHT = PX**2 / 2 + PY**2 / 2 - XY**2 / 4
assert PM**2 < RIGHT
# the comparison triangle with the side [x, y] on a horizontal line
S = (PX**2 - PY**2 + XY**2) / (2 * XY)
PLANE = {"p": complex(S, math.sqrt(PX**2 - S**2)), "x": 0j, "y": complex(XY, 0), "m": complex(XY / 2, 0)}
assert math.isclose(abs(PLANE["p"] - PLANE["y"]), PY)
assert math.isclose(abs(PLANE["p"] - PLANE["m"]) ** 2, RIGHT)
ALT = ("Left: a triangle with the corners p, x and y in a disc, with sides that bend toward the inside, and a coloured "
       f"line of the length {PM:.2f} from p to the midpoint m of the lower side. Right: the triangle in the plane with "
       f"the same sides. There the coloured line has the length {math.sqrt(RIGHT):.2f}.")


def xy(pts):
    return [(z.real, z.imag) for z in pts]


@figure("g17-catz-cn", size=(0.95 * FULL, 2.45), panels=2, share=False, alt=ALT)
def cn(a, b):
    a.view(-1.06, 1.06, -1.06, 1.06)
    a.circle((0, 0), 1.0, color="muted", width=0.6)
    for z, w in ((P, X), (P, Y), (X, Y)):
        a.path(xy(geodesic(z, w)), color="ink", width=1.1)
    a.path(xy(geodesic(P, M)), color="accent", width=1.8)
    for z, name, pos in ((P, "p", "right"), (X, "x", "above"), (Y, "y", "above"), (M, "m", "below")):
        a.point((z.real, z.imag), name, pos=pos, r=1.9)
    z = along(P, M, 0.6)
    a.label((z.real, z.imag), f"{PM:.2f}", pos="right", color="accent", size="footnotesize")
    q = PLANE
    b.view(-0.1 * XY, 1.1 * XY, -0.2 * XY, max(1.0 * XY, 1.12 * q["p"].imag))
    b.path(xy([q["p"], q["x"], q["y"]]), color="ink", width=1.1, closed=True)
    b.path(xy([q["p"], q["m"]]), color="accent", width=1.8)
    for name, pos in (("p", "above"), ("x", "below"), ("y", "below"), ("m", "below")):
        b.point((q[name].real, q[name].imag), r"\bar{" + name + "}", pos=pos, r=1.9)
    z = 0.45 * q["p"] + 0.55 * q["m"]
    b.label((z.real, z.imag), f"{math.sqrt(RIGHT):.2f}", pos="right", color="accent", size="footnotesize")
    a.caption = "the disc model"
    b.caption = "the plane"
