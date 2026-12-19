"""T4, Chapter 1, fig:cubc-opening. The tangent to y^2 = x^3 - 2 at (3, 5).

The tangent at (3, 5) has slope 3x^2 / (2y) = 27/10. It meets the curve again at (129/100, 383/1000), and the
reflection (129/100, -383/1000) is on the curve too. The program checks these numbers with exact fractions.
"""

import math
from fractions import Fraction as F

from mhb.figlib import WIDE, figure


def on(x, y):
    return y * y == x ** 3 - 2


P = (F(3), F(5))
SLOPE = 3 * P[0] ** 2 / (2 * P[1])
assert SLOPE == F(27, 10) and on(*P)
R = (F(129, 100), F(383, 1000))
assert on(*R) and on(R[0], -R[1])
assert R[1] == P[1] + SLOPE * (R[0] - P[0])
# the roots of x^3 - (5 + s(x - 3))^2 + 2 sum to s^2, so the third root is s^2 - 6
assert SLOPE ** 2 - 2 * P[0] == R[0]
X0 = 2 ** (1 / 3)

ALT = ("The curve y^2 = x^3 - 2, one piece that starts at the cube root of 2 on the x-axis and opens to the right, "
       "symmetric in the x-axis. The tangent line at (3, 5) with slope 27/10 meets the curve again at (129/100, "
       "383/1000), just above the x-axis. Its mirror image (129/100, -383/1000) below the axis is also marked.")


def line(x):
    return float(P[1] + SLOPE * (F(x) - P[0]))


@figure("t4-cubc-opening", size=(WIDE, 2.9), aspect="auto", alt=ALT)
def plot(c):
    c.axes(-0.4, 4.0, -6.8, 6.8, xlabel="x", ylabel="y", xticks=[1, 2, 3], yticks=[-5, 5], over=0.2)
    xs = [X0 + (3.75 - X0) * (i / 300) ** 2 for i in range(301)]
    up = [(x, math.sqrt(max(x ** 3 - 2, 0))) for x in xs]
    c.curve([(x, -y) for x, y in reversed(up)] + up, color="accent")
    c.segment((1.12, line(1.12)), (3.55, line(3.55)), color="ink", width=0.7)
    c.point((3, 5), r"(3, 5)", pos="above left", color="ink", size="footnotesize")
    c.point((float(R[0]), float(R[1])), r"(\tfrac{129}{100}, \tfrac{383}{1000})", pos="above left", color="ink",
            size="footnotesize")
    c.point((float(R[0]), -float(R[1])), r"(\tfrac{129}{100}, -\tfrac{383}{1000})", pos="below left",
            color="accent", size="footnotesize")
    c.segment((float(R[0]), float(R[1])), (float(R[0]), -float(R[1])), color="muted", width=0.5, dash="dashed")
