"""T4, Chapter 5, fig:tdsc-selmer-cubic.

The real points of Selmer's cubic 3x^3 + 4y^3 + 5 = 0 in the plane z = 1. Solving for y gives one real cube root
for each x, so the curve is a single branch, the graph of y = -((5 + 3x^3)/4)^(1/3). It is asymptotic to the line
y = -(3/4)^(1/3) x, where 3x^3 + 4y^3 = 0. It crosses the axes at x = -(5/3)^(1/3) and y = -(5/4)^(1/3).

The method: the program samples the graph, checks the equation at every sample and the approach to the asymptote, and
checks that 3x^3 + 4y^3 + 5z^3 = 0 has no solution in integers with 0 < max(|x|, |y|, |z|) <= 25, as Selmer proved
for all integers.
"""

import math

from mhb.figlib import figure


def cbrt(t):
    return math.copysign(abs(t) ** (1 / 3), t)


K = cbrt(3 / 4)
PTS = [(x, -cbrt((5 + 3 * x ** 3) / 4)) for x in [-3.2 + 6.4 * k / 400 for k in range(401)]]
assert all(abs(3 * x ** 3 + 4 * y ** 3 + 5) < 1e-9 for x, y in PTS)
assert abs(PTS[0][1] + K * PTS[0][0]) < 0.2 and abs(PTS[-1][1] + K * PTS[-1][0]) < 0.2
X0, Y0 = -cbrt(5 / 3), -cbrt(5 / 4)
assert abs(3 * X0 ** 3 + 5) < 1e-9 and abs(4 * Y0 ** 3 + 5) < 1e-9
CUBES = {}
for z in range(-25, 26):
    CUBES.setdefault(5 * z ** 3, []).append(z)
assert not any(3 * x ** 3 + 4 * y ** 3 == 0 and (x, y) != (0, 0) for x in range(-25, 26) for y in range(-25, 26))
assert not any(-(3 * x ** 3 + 4 * y ** 3) in CUBES for x in range(-25, 26) for y in range(-25, 26)
               if (x, y) != (0, 0))

ALT = ("Axes x and y from -3 to 3. A single smooth curve runs from the upper left to the lower right, crossing the "
       "x-axis near -1.19 and the y-axis near -1.08. A dashed line through the origin with slope about -0.91 is the "
       "asymptote, which the curve approaches at both ends.")


@figure("t4-tdsc-selmer-cubic", size=(3.4, 3.0), aspect="equal", alt=ALT)
def selmer_cubic(c):
    c.view(-3.3, 3.4, -3.2, 3.2)
    c.axes(-3.0, 3.0, -3.0, 3.0, xticks=(-2, 2), yticks=(-2, 2), over=0.25)
    c.segment((-3.0, 3.0 * K), (3.0, -3.0 * K), color="muted", dash="dashed", width=0.6)
    c.curve([(x, y) for x, y in PTS if -3.0 <= y <= 3.0])
    c.label((2.1, -2.1 * K), r"3x^3 + 4y^3 = 0", pos="above right", size="footnotesize", color="muted")
    c.label((-1.9, 1.4), r"3x^3 + 4y^3 + 5 = 0", pos="left", size="footnotesize")
