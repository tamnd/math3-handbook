"""T4, Chapter 5, fig:tdsc-covering.

The 2-covering C_{-3,-1} of y^2 = x^3 - 36x, with roots e = (0, 6, -6), in the space t = 1. Its equations
d1 u^2 - d2 v^2 = (e2 - e1) and d1 u^2 - d1 d2 w^2 = (e3 - e1) become v^2 - 3u^2 = 6 and u^2 + w^2 = 2. Left: the
two closed curves where these quadrics meet, one with v > 0 and one with v < 0, drawn in an oblique view of
(u, w, v) space, with the rational point (1, 3, 1). Right: the map (u, v, w) -> (-3u^2, 3uvw) sends both curves onto
the oval of E, and (1, 3, 1) to P = (-3, 9).

The method: the program parametrizes u = sqrt(2) cos s, w = sqrt(2) sin s and v = +-sqrt(6 + 3u^2), checks both
equations and the image point on E at every sample, and checks the rational point and its image exactly.
"""

import math

from mhb.figlib import FULL, figure

D1, D2, E = -3, -1, (0, 6, -6)


def eqs(u, v, w):
    return (D1 * u * u - D2 * v * v - (E[1] - E[0]), D1 * u * u - D1 * D2 * w * w - (E[2] - E[0]))


def image(u, v, w):
    return (E[0] + D1 * u * u, D1 * D2 * u * v * w)


assert eqs(1, 3, 1) == (0, 0) and image(1, 3, 1) == (-3, 9)

CURVES = []
for sgn in (1, -1):
    pts = []
    for k in range(241):
        s = 2 * math.pi * k / 240
        u, w = math.sqrt(2) * math.cos(s), math.sqrt(2) * math.sin(s)
        v = sgn * math.sqrt(6 + 3 * u * u)
        f, g = eqs(u, v, w)
        x, y = image(u, v, w)
        assert abs(f) < 1e-9 and abs(g) < 1e-9 and abs(y * y - x ** 3 + 36 * x) < 1e-7 and -6 - 1e-9 <= x <= 0
        pts.append((u, v, w))
    CURVES.append(pts)


def proj(u, v, w):
    return (u + 0.45 * w, v + 0.75 * w)


def oval(a, b, n=160):
    xs = [a + (b - a) * (1 - math.cos(math.pi * k / n)) / 2 for k in range(n + 1)]
    top = [(x, math.sqrt(max(x ** 3 - 36 * x, 0))) for x in xs]
    return top + [(x, -y) for x, y in reversed(top)][1:]


ALT = ("Two panels. Left: axes u, v and w drawn in perspective, with two closed loops, one above the u-w plane "
       "between heights about 2.4 and 3.5 and one mirror image below. A dot on the upper loop is labelled (1, 3, 1). "
       "Right: the oval of y^2 = x^3 - 36x between x = -6 and x = 0, drawn in the same colour, with the dot "
       "P = (-3, 9) on its top.")


@figure("t4-tdsc-covering", size=(FULL, 2.7), panels=2, share=False, aspect="auto", alt=ALT)
def covering(a, b):
    a.view(-2.6, 2.9, -5.2, 5.6)
    o = proj(0, 0, 0)
    a.arrow(proj(-2.0, 0, 0), proj(2.2, 0, 0), color="muted", label="u", pos="right")
    a.arrow(proj(0, -4.1, 0), proj(0, 4.2, 0), color="muted", label="v", pos="above")
    a.arrow(proj(0, 0, -1.8), proj(0, 0, 2.0), color="muted", label="w", pos="above right")
    assert o == (0, 0)
    for pts in CURVES:
        a.curve([proj(*p) for p in pts], closed=True)
    a.point(proj(1, 3, 1), "(1, 3, 1)", pos="right")
    a.caption = "$C_{-3,-1}$"
    b.view(-7.2, 1.4, -11.5, 12.0)
    b.axes(-6.9, 1.0, -10.5, 10.5, xticks=(-3,), yticks=(-9, 9), zero="", over=0.3)
    b.curve(oval(-6.0, 0.0))
    b.point((-3, 9), "P = (-3, 9)", pos="above")
    b.caption = "The oval of $E$"
