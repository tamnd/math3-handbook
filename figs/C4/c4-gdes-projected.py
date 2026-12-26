"""C4, Chapter 6, fig:gdes-projected. The projected gradient method on a quadratic over a triangle.

f(x, y) = ((x - 1)^2 + 4 (y - 0.8)^2)/2 on the triangle C: x >= 0, y >= 0, x + y <= 1. Here L = 4, and the step is
t = 1/4. The unconstrained minimizer (1, 0.8) lies outside C. The minimizer over C is x* = (0.36, 0.64) on the edge
x + y = 1, with f* = 0.256: the gradient there is (-0.64, -0.64), so minus the gradient is normal to the edge. From
x_0 = (0, 0) each step goes to y_k = x_k - t grad f(x_k) and projects back: y_0 = (0.25, 0.8), x_1 = (0.225, 0.775),
y_1 = (0.41875, 0.8), x_2 = (0.309375, 0.690625), y_2 = (0.48203125, 0.8), x_3 = (0.341015625, 0.658984375). After the
first step the iterates stay on the edge, and the distance to x* shrinks by the factor 3/8 at each step. The values
f(x_k) - f* are 1.524, 0.0456, 0.00641, 0.00090. The program checks all these numbers with the exact projection onto
the edge and the level set f = f*, which touches the edge at x*."""

import math
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

M = (Fr(1), Fr(4, 5))


def f(p):
    return ((p[0] - M[0]) ** 2 + 4 * (p[1] - M[1]) ** 2) / 2


def grad(p):
    return (p[0] - M[0], 4 * (p[1] - M[1]))


def proj(y):
    """The projection onto C, for the points met here (y >= 0): onto the edge x + y = 1 when x + y > 1."""
    assert y[0] >= 0 and y[1] >= 0
    s = y[0] + y[1]
    if s <= 1:
        return y
    d = (s - 1) / 2
    x = (y[0] - d, y[1] - d)
    assert x[0] >= 0 and x[1] >= 0
    return x


T = Fr(1, 4)
XS, YS = [(Fr(0), Fr(0))], []
for k in range(6):
    g = grad(XS[-1])
    YS.append((XS[-1][0] - T * g[0], XS[-1][1] - T * g[1]))
    XS.append(proj(YS[-1]))
XSTAR = (Fr(9, 25), Fr(16, 25))
FSTAR = Fr(32, 125)
assert f(XSTAR) == FSTAR and grad(XSTAR) == (Fr(-16, 25), Fr(-16, 25))
assert YS[0] == (Fr(1, 4), Fr(4, 5)) and XS[1] == (Fr(9, 40), Fr(31, 40))
assert XS[2] == (Fr(99, 320), Fr(221, 320)) and float(XS[3][0]) == 0.341015625
for k in range(1, 6):
    assert XS[k + 1][0] - XSTAR[0] == Fr(3, 8) * (XS[k][0] - XSTAR[0])
assert [round(float(f(x) - FSTAR), 5) for x in XS[:4]] == [1.524, 0.04556, 0.00641, 0.0009]
# The level set f = f* is an ellipse with the semi-axes sqrt(2 f*) and sqrt(f*/2); it touches the edge at x*:
# on the edge (s, 1 - s), f - f* = (5/2)(s - 9/25)^2 >= 0.
for s in (Fr(0), Fr(1, 5), Fr(9, 25), Fr(1, 2), Fr(1)):
    assert f((s, 1 - s)) - FSTAR == Fr(5, 2) * (s - Fr(9, 25)) ** 2


def ellipse(c, n=160):
    a, b = math.sqrt(2 * c), math.sqrt(c / 2)
    return [(1 + a * math.cos(2 * math.pi * i / n), 0.8 + b * math.sin(2 * math.pi * i / n)) for i in range(n)]


def P(p):
    return (float(p[0]), float(p[1]))


ALT = ("Two panels. (a) A tinted triangle with corners (0, 0), (1, 0) and (0, 1). Nested ellipses are centred at the "
       "point (1, 0.8) outside the triangle, and one of them touches the slanted edge at x* = (0.36, 0.64). From the "
       "corner (0, 0) a dashed arrow goes up to a point outside the triangle, and a short solid segment goes back to "
       "the edge. (b) An enlarged view near the edge: three pairs of a dashed arrow, which leaves the edge, and a "
       "solid segment at right angles to the edge, which comes back to it; the points on the edge move by a shorter "
       "step each time and close in on x*.")


def scene(c, zoom):
    c.region([(0, 0), (1, 0), (0, 1)], color="muted", edge="ink")
    for lv in (0.05, float(FSTAR), 0.6):
        c.polygon(ellipse(lv), color="accent" if lv == float(FSTAR) else "muted",
                  width=0.9 if lv == float(FSTAR) else 0.5)
    for k in range(4 if zoom else 1):
        c.arrow(P(XS[k]), P(YS[k]), color="ink", width=0.7, dash="dashed")
        c.segment(P(YS[k]), P(XS[k + 1]), color="accent", width=1.0)
        c.point(P(YS[k]), r=1.2)
        if zoom and k < 3:
            c.label(P(YS[k]), f"y_{k}", pos="above", size="footnotesize")


@figure("c4-gdes-projected", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def projected(a, b):
    a.view(-0.12, 1.3, -0.12, 1.12)
    scene(a, False)
    a.point((0, 0), label="x_0", pos="below left", size="footnotesize")
    a.point(P(XS[1]), label="x_1", pos="left", size="footnotesize")
    a.point(P(XSTAR), label="x^*", pos="below left", color="accent", size="footnotesize")
    a.point((1, 0.8), hollow=True, label="(1, 0.8)", pos="below", size="footnotesize")
    a.label((0.25, 0.22), "C", size="")
    a.caption = "the triangle $C$"
    b.view(0.18, 0.52, 0.58, 0.86)
    scene(b, True)
    for k, pos in ((1, "below left"), (2, "below left"), (3, "below left")):
        b.point(P(XS[k]), label=f"x_{k}", pos=pos, size="footnotesize")
    b.point(P(XSTAR), label="x^*", pos="below left", color="accent", size="footnotesize")
    b.caption = "near the edge"
