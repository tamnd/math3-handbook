"""F12, Chapter 8, fig:ancl-newton. The first step of Newton's example y^3 - 2y - 5 = 0 (De analysi, in the
Commercium epistolicum 1712, p. 9). From the guess y = 2, where the value is -1 and the slope is 10, the tangent
meets the axis at 2.1; this is Newton's p = 0.1 from 10p - 1 = 0. At 2.1 the value is 0.061, and the next tangent
meets the axis at 2.0945681..., close to the root 2.0945514815... . The program checks these numbers."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402


def f(y):
    return y ** 3 - 2 * y - 5


def df(y):
    return 3 * y * y - 2


Y0 = 2.0
Y1 = Y0 - f(Y0) / df(Y0)
Y2 = Y1 - f(Y1) / df(Y1)
ROOT = 2.0945514815423265
assert math.isclose(f(Y0), -1.0) and math.isclose(df(Y0), 10.0) and math.isclose(Y1, 2.1)
assert math.isclose(f(Y1), 0.061) and math.isclose(df(Y1), 11.23)
assert math.isclose(Y2, 2.0945681211, abs_tol=1e-10) and abs(f(ROOT)) < 1e-14
X0, X1 = 1.9, 2.2
assert f(1.93) > -1.9 and f(X1) < 1.3

ALT = ("The graph of y cubed minus 2y minus 5 for y from about 1.93 to 2.2, a curve that rises from below the axis "
       "and crosses it a little to the right of 2.09. At y = 2 a dot marks the value -1 on the curve, and the tangent "
       "there, drawn in a dashed line, runs up to the axis at 2.1, where a second dot sits. The curve crosses the "
       "axis just to the left of that dot.")


@figure("f12-ancl-newton", size=(3.4, 2.4), aspect="auto", alt=ALT)
def draw(c):
    c.axes(X0, X1, -1.9, 1.3, xlabel="y", ylabel="", xticks=[2.0, 2.1], yticks=[-1.0], origin=(X0, 0.0),
           xticklabels=["", ""], zero="")
    c.function(f, 1.93, X1, color="series1", width=style.CURVE)
    c.segment((Y0 - 0.02, f(Y0) - 0.2), (Y1 + 0.01, 0.1), color="series2", width=style.VECTOR, dash="dashed")
    c.helper((Y0, 0.0), (Y0, f(Y0)))
    c.point((Y0, f(Y0)), "(2, -1)", pos="left", size="footnotesize")
    c.point((Y0, 0.0), "2", pos="above", size="footnotesize", r=1.3)
    c.point((Y1, 0.0), "2.1", pos="below right", size="footnotesize", r=1.3)
    c.label((2.02, 0.6), "y^3 - 2y - 5", pos="center", size="footnotesize", color="series1")
