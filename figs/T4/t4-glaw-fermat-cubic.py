"""T4, Chapter 2, fig:glaw-fermat-cubic.

Left: the real points of the Fermat cubic u^3 + v^3 = 1, the graph of v = cbrt(1 - u^3), with its asymptote u + v = 0,
dashed. The asymptote is the tangent at the flex [1 : -1 : 0] at infinity. Right: the Weierstrass model
Y^2 = X^3 - 432, which crosses the X-axis at the cube root of 432, about 7.56. The points (1, 0) and (0, 1) on the left
go to (12, 36) and (12, -36) on the right under (u, v) -> (12/(u + v), 36(u - v)/(u + v)).

The method: the program checks the map on the two points, and checks on a sample of points of the cubic that the map
lands on the model.
"""

import math

from mhb.figlib import FULL, figure


def cbrt(t):
    return math.copysign(abs(t) ** (1 / 3), t)


def to_model(u, v):
    return (12 / (u + v), 36 * (u - v) / (u + v))


assert to_model(1, 0) == (12, 36) and to_model(0, 1) == (12, -36)
for k in range(1, 40):
    u = -3 + 0.15 * k
    v = cbrt(1 - u ** 3)
    if abs(u + v) > 0.05:
        X, Y = to_model(u, v)
        assert abs(Y * Y - (X ** 3 - 432)) < 1e-6 * max(1, abs(X) ** 3)
ROOT = 432 ** (1 / 3)


def model(x1, n=300):
    xs = [ROOT + (x1 - ROOT) * (1 - math.cos(math.pi * k / (2 * n))) for k in range(n + 1)]
    top = [(x, math.sqrt(max(x ** 3 - 432, 0))) for x in xs]
    return [(x, -y) for x, y in reversed(top)] + top[1:]


ALT = ("Two panels. On the left, a curve that runs from the upper left to the lower right, close to the dashed line "
       "u + v = 0 at both ends and bulging out to pass through (1, 0) and (0, 1). On the right, a curve that opens to "
       "the right from a point near 7.56 on the X-axis, with the points (12, 36) and (12, -36) marked.")


@figure("t4-glaw-fermat-cubic", size=(FULL, 2.6), panels=2, share=False, aspect="auto", alt=ALT)
def fermat(a, b):
    a.view(-2.9, 3.0, -2.9, 3.0)
    a.axes(-2.6, 2.6, -2.6, 2.6, xlabel="u", ylabel="v", xticks=[-2, 2], yticks=[-2, 2], over=0.25, zero="")
    a.line((-2.6, 2.6), (2.6, -2.6), color="muted", width=0.6, dash="dashed")
    a.curve([(u, cbrt(1 - u ** 3)) for u in [-2.6 + 5.2 * k / 600 for k in range(601)]])
    a.point((1, 0), "(1, 0)", pos="above right")
    a.point((0, 1), "(0, 1)", pos="above right")
    a.label((-1.0, 0.55), "u + v = 0", pos="left", size="small")
    a.caption = "The cubic"
    b.view(-2, 22, -100, 100)
    b.axes(0, 20.5, -90, 90, xlabel="X", ylabel="Y", xticks=[10], yticks=[-50, 50], over=1.0, zero="")
    b.curve(model(20.5))
    b.point((12, 36), "(12, 36)", pos="below right")
    b.point((12, -36), "(12, -36)", pos="above right")
    b.caption = "The Weierstrass model"
