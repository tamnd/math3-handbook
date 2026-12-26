"""T8, Chapter 7, fig:dsie-two-solutions. The point (5/4, 63/50) near (alpha, alpha), alpha = 2^(1/3), with the box of
the exponent 2.4 and the curve P = 0 for P = 2x^3 + 2 - 3x^2 y.

The program checks with fractions that the point is on the curve, and that it lies in the box. The vertical scale is
enlarged 100 times; the tick labels are the true values of y - alpha.
"""

from fractions import Fraction

from mhb.figlib import figure

A = 2 ** (1 / 3)
X, Y = Fraction(5, 4), Fraction(63, 50)
assert 2 * X**3 + 2 - 3 * X**2 * Y == 0
BX, BY = 4 ** -2.4, 50 ** -2.4
assert abs(float(X) - A) <= BX and abs(float(Y) - A) <= BY
E = 100  # enlargement of the vertical scale


def curve(x):
    return (2 * x**3 + 2) / (3 * x**2)


ALT = ("Axes for x - alpha from -0.05 to 0.05 and for y - alpha from -0.0002 to 0.0004. A box around the origin goes "
       "0.036 to each side and 0.000084 up and down. A curve like a parabola touches the horizontal axis at the "
       "origin and opens upward. The point (5/4, 63/50) is on the curve inside the box, to the left of the origin.")


@figure("t8-dsie-two-solutions", size=(4.4, 2.6), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.062, 0.066, -0.032, 0.052)
    c.axes(-0.05, 0.05, -0.02, 0.04, xlabel="x - \\alpha", ylabel="y - \\alpha", xticks=[-0.04, 0.04],
           yticks=[0.02, 0.04], xticklabels=["-0.04", "0.04"], yticklabels=["0.0002", "0.0004"], zero="",
           over=0.004)
    c.region([(-BX, -E * BY), (BX, -E * BY), (BX, E * BY), (-BX, E * BY)], color="series3", edge="series3", width=0.5)
    pts = [(x - A, E * (curve(x) - A)) for x in [A - 0.0245 + k * 0.0001 for k in range(491)]]
    assert all(-0.001 < y < 0.0495 for _, y in pts)
    c.path(pts, color="series1", width=1.1)
    c.point((float(X) - A, E * (float(Y) - A)), color="series2", r=2.2)
    c.label((-0.0095, 0.0042), "(5/4, 63/50)", pos="left", color="series2", size="footnotesize", gap=3)
