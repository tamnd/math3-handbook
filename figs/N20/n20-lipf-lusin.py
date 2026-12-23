"""N20, Chapter 2, fig:lipf-lusin. A Lipschitz function with five corners and a function of class C^1.

f is linear between its corners. On the interval (c - d, c + d) around a corner c the function g is the parabola that has the
values and the slopes of f at both ends. The program checks this, and that the parabola for |x| is (x^2 + d^2) / (2 d).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

CORNERS = [1.0, 2.3, 3.4, 4.7, 5.7]
SLOPES = [1.0, -0.6, 0.5, -0.9, 0.8, -0.3]
D = 0.3
END = 6.6
assert all(b - a > 2 * D for a, b in zip(CORNERS, CORNERS[1:]))
Y0 = 0.55


def f(x):
    y, at = Y0, 0.0
    for c, m in zip(CORNERS + [math.inf], SLOPES):
        if x <= c:
            return y + m * (x - at)
        y, at = y + m * (c - at), c


def rounded(x, c, y, m0, m1, d):
    """The parabola with the slope m0 at c - d and m1 at c + d that is tangent to both lines through (c, y)."""
    return y + m0 * (x - c) + (m1 - m0) * (x - c + d) ** 2 / (4 * d)


def g(x):
    for i, c in enumerate(CORNERS):
        if abs(x - c) < D:
            return rounded(x, c, f(c), SLOPES[i], SLOPES[i + 1], D)
    return f(x)


for x in np.linspace(-0.3, 0.3, 13):
    assert math.isclose(rounded(x, 0, 0, -1, 1, 0.3), (x * x + 0.09) / 0.6)
H = 1e-6
for i, c in enumerate(CORNERS):
    for e, m in ((c - D, SLOPES[i]), (c + D, SLOPES[i + 1])):
        assert math.isclose(rounded(e, c, f(c), SLOPES[i], SLOPES[i + 1], D), f(e), abs_tol=1e-12)
        for s in (-H, H):
            assert math.isclose((g(e + s) - g(e)) / s, m, abs_tol=1e-5)
    assert abs(g(c) - f(c)) > 0.05
ALT = ("A thin broken line with five corners and a thick smooth curve. The two agree except near the corners, where the thick "
       "curve goes round the corner. The five intervals below the corners are marked on the axis and shaded.")


@figure("n20-lipf-lusin", size=(FULL * 0.9, 2.0), alt=ALT)
def draw(c):
    top = 1.9
    c.view(-0.25, END + 0.4, -0.3, top)
    for a in CORNERS:
        c.region([(a - D, 0), (a + D, 0), (a + D, top - 0.05), (a - D, top - 0.05)], color="muted", k=0.86)
        c.segment((a - D, 0), (a + D, 0), color="ink", width=2.6)
    c.axes(0, END, 0, 1.65, xlabel="x", ylabel="", xticks=(), yticks=(), over=0.2)
    xs = sorted(set(np.linspace(0, END, 265)) | {a + s * D for a in CORNERS for s in (-1, 1)})
    c.curve([(x, g(x)) for x in xs], width=2.0)
    c.path([(x, f(x)) for x in [0.0] + CORNERS + [END]], color="ink", width=0.7)
