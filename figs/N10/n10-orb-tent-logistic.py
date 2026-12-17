"""N10, Chapter 1, fig:orb-tent-logistic. The tent map T, the logistic map L(x) = 4x(1 - x) and the conjugacy
h(x) = sin^2(pi x / 2) with h o T = L o h.

The three panels are the graphs of T, h and L on [0, 1]. One point is followed around the square: x = 0.3 goes to
T(x) = 0.6 under T, and to h(x) = sin^2(0.15 pi) = 0.2061 under h; then L(h(x)) = h(T(x)) = sin^2(0.3 pi) = 0.6545.
The program checks the identity h(T(x)) = L(h(x)) at 1001 points to 1e-12, that h is increasing with h(0) = 0 and
h(1) = 1, and the four numbers.
"""

import math

from n10kit import draw_graph, logistic, tent

from mhb.figlib import FULL, figure, style

L = logistic(4.0)


def h(x):
    return math.sin(math.pi * x / 2) ** 2


xs = [k / 1000 for k in range(1001)]
assert max(abs(h(tent(x)) - L(h(x))) for x in xs) < 1e-12
assert all(h(a) < h(b) for a, b in zip(xs, xs[1:])) and h(0) == 0 and abs(h(1) - 1) < 1e-15
X = 0.3
TX, HX = tent(X), h(X)
assert abs(TX - 0.6) < 1e-15 and abs(HX - 0.2061) < 1e-4 and abs(L(HX) - 0.6545) < 1e-4
assert abs(L(HX) - h(TX)) < 1e-14

ALT = ("Three square graphs over [0, 1]. Left: the tent map, rising from 0 to 1 and falling back. Middle: the "
       "increasing S-shaped graph of h. Right: the parabola of the logistic map. In each panel dashed accent lines "
       "mark one input and its image: 0.3 to 0.6 under the tent, 0.3 to 0.21 under h, 0.21 to 0.65 under the "
       "logistic map.")


def panel(c, g, x, gx, lx, cap):
    c.view(-0.08, 1.14, -0.08, 1.14)
    c.axes(0, 1, 0, 1, xlabel="x", ylabel="", xticks=[1], yticks=[1], over=0.05)
    draw_graph(c, g, 0, 1)
    c.path([(x, 0), (x, gx), (0, gx)], color="accent", width=style.CTRL, dash="dashed")
    c.point((x, gx), color="accent", r=1.6)
    c.label((x, 0), lx, pos="below", size="footnotesize", gap=2.6)
    c.caption = cap


@figure("n10-orb-tent-logistic", size=(FULL, 1.95), panels=3, alt=ALT)
def tent_logistic(a, b, c):
    panel(a, tent, X, TX, "x", "$T$")
    panel(b, h, X, HX, "x", "$h$")
    panel(c, L, HX, L(HX), "h(x)", "$L$")
