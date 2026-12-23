"""G12, Chapter 5, fig:lhaa-fibres.

The group G of the maps x -> a x + b and the subgroup H of the translations. (a) The level curves of a function f on G
with compact support in the half-plane (b to the right, a upward), with some fibers gH, which are horizontal. (b) The
function f^H(a) = integral of f(gh) over H, with a upward and the value to the right.

The program computes f^H by the midpoint rule from the product (a, b)(1, t) = (a, b + a t), compares it with the
integral of f(a, b) db divided by a, and checks that the integral of f^H da/a is that of f da db/a^2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

A0, RA, RB, S = 1.6, 1.1, 1.3, 0.5          # the support is the ellipse rho <= 1


def rho2(a, b):
    return ((a - A0) / RA) ** 2 + ((b - S * (a - A0)) / RB) ** 2


def f(a, b):
    return np.maximum(0.0, 1 - rho2(a, b)) ** 2


def product(g, h):
    return g[0] * h[0], g[0] * h[1] + g[1]


def fiber(a, n=4000, b0=0.0):
    """The integral over H of f((a, b0)(1, t)) dt."""
    w = 8.0 / a
    t = -w / 2 + (np.arange(n) + 0.5) * w / n
    x, y = product((a, b0), (1.0, t))
    return float(np.sum(f(x, y)) * w / n)


def exact(a):
    u = 1 - ((a - A0) / RA) ** 2
    return 0.0 if u <= 0 else RB * 16 / 15 * u ** 2.5 / a


for a in (0.7, 1.0, 1.6, 2.3):
    assert math.isclose(fiber(a), exact(a), abs_tol=1e-5) and math.isclose(fiber(a, b0=0.4), exact(a), abs_tol=1e-5)
n = 1500
A = A0 - RA + (np.arange(n) + 0.5) * 2 * RA / n
B = -3 + (np.arange(n) + 0.5) * 6 / n
whole = float(np.sum(f(A[:, None], B[None, :]) / A[:, None] ** 2) * (2 * RA / n) * (6 / n))
assert math.isclose(sum(exact(a) / a for a in A) * 2 * RA / n, whole, abs_tol=1e-4)
LEVELS = (0.0, 0.2, 0.4, 0.6, 0.8)
FIB = (0.8, 1.2, 1.6, 2.0, 2.4)
ALT = ("On the left closed curves around a point in the half-plane, crossed by five horizontal lines. On the right a curve "
       "beside a vertical axis: at each height it shows the integral along the horizontal line of the left picture.")


def level(v):
    r = math.sqrt(1 - math.sqrt(v))
    t = np.linspace(0, 2 * math.pi, 120, endpoint=False)
    a = A0 + r * RA * np.cos(t)
    b = S * (a - A0) + r * RB * np.sin(t)
    assert np.allclose(f(a, b), v, atol=1e-12)
    return list(zip(b, a))


@figure("g12-lhaa-fibres", size=(FULL, 2.6), panels=2, ratios=(1.25, 1.0), alt=ALT)
def picture(l, r):
    for i, v in enumerate(LEVELS):
        l.path(level(v), closed=True, color="accent", width=1.0, fill=tint("accent", 0.95 - 0.13 * i), layer=1)
    for a in FIB:
        l.path([(-1.9, a), (2.0, a)], color="ink", width=0.6)
        r.path([(0, a), (exact(a), a)], color="ink", width=0.6)
    l.path([(-1.9, 0), (2.2, 0)], color="ink", width=0.5, arrow="->", dash="dashed", layer=0)
    l.path([(-1.9, 0), (-1.9, 3.1)], color="ink", width=0.5, arrow="->", layer=0)
    l.label((2.2, 0), "b", pos="below", gap=3)
    l.label((-1.9, 3.1), "a", pos="above", gap=2)
    l.label((2.0, 2.0), "gH", pos="right", gap=3)
    r.path([(0, 0), (1.7, 0)], color="ink", width=0.5, arrow="->", layer=0)
    r.path([(0, 0), (0, 3.1)], color="ink", width=0.5, arrow="->", layer=0)
    r.label((0, 3.1), "a", pos="above", gap=2)
    r.label((1.7, 0), "f^H", pos="below", gap=3)
    r.tick((1, 0), (0, 1))
    r.label((1, 0), "1", pos="below", gap=3, size="footnotesize")
    for c, x in ((l, -1.9), (r, 0)):
        for a in (1, 2):
            c.tick((x, a), (1, 0))
            c.label((x, a), str(a), pos="left", gap=3, size="footnotesize")
    r.curve([(exact(a), a) for a in np.linspace(A0 - RA, A0 + RA, 160)])
    l.caption, r.caption = "", ""
