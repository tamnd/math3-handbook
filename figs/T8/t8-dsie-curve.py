"""T8, Chapter 7, fig:dsie-curve. The curve x^3 - 2y^3 = 1, its asymptote x = 2^(1/3) y and four lattice points.

The program checks the values of x^3 - 2y^3 at the four points with integers.
"""

from math import copysign

from mhb.figlib import figure

A = 2 ** (1 / 3)
ON = [(1, 0), (-1, -1)]
NEAR = [(4, 3), (5, 4)]
assert [x**3 - 2 * y**3 for x, y in ON] == [1, 1]
assert [x**3 - 2 * y**3 for x, y in NEAR] == [10, -3]


def cbrt(t):
    return copysign(abs(t) ** (1 / 3), t)


CURVE = [(cbrt(1 + 2 * y**3), y) for y in [-1.9 + k * 0.005 for k in range(1301)]]
assert all(abs(x**3 - 2 * y**3 - 1) < 1e-9 for x, y in CURVE)

ALT = ("Axes with x from -2.5 to 6.5 and y from -2 to 4.6. The dashed line x = 1.26 y through the origin. The curve "
       "x^3 - 2y^3 = 1 crosses the x axis at x = 1 and comes closer and closer to the dashed line in both directions. "
       "Filled points at (1, 0) and (-1, -1) on the curve. Hollow points at (4, 3) and (5, 4) near it.")


@figure("t8-dsie-curve", size=(4.3, 3.2), aspect="equal", alt=ALT)
def plot(c):
    c.view(-2.8, 7.0, -2.4, 5.2)
    c.axes(-2.4, 6.3, -2.0, 4.6, xticks=[2, 4, 6], yticks=[2, 4], zero="", over=0.3)
    c.path([(A * -1.9, -1.9), (A * 4.6, 4.6)], color="muted", width=0.8, dash="dashed")
    c.path(CURVE, color="series1", width=1.2)
    for p in ON:
        c.point(p, color="series1", r=2)
    for p in NEAR:
        c.point(p, color="series2", hollow=True, r=2.2)
    c.label((1, 0), "(1, 0)", pos="below right", size="footnotesize")
    c.label((-0.75, -1.37), "(-1, -1)", pos="center", size="footnotesize")
    c.label((4, 3), "(4, 3)", pos="right", size="footnotesize", color="series2")
    c.label((5, 4), "(5, 4)", pos="right", size="footnotesize", color="series2")
