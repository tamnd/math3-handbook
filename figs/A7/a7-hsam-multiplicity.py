"""A7, Chapter 9, fig:hsam-multiplicity. A line y = ax through the node of y^2 = x^2 + x^3.

On the line the equation becomes x^2 (a^2 - 1 - x) = 0: a double root at 0 and one more at x = a^2 - 1. The program
checks this for the drawn slope a = 1/2 and checks the parameter form (t^2 - 1, t^3 - t) of the curve.
"""

from mhb.figlib import WIDE, figure

C = 0.5
T = [-1.42 + 2.84 * k / 160 for k in range(161)]
NODE = [(t * t - 1, t ** 3 - t) for t in T]
assert all(abs(y * y - x * x - x ** 3) < 1e-9 for x, y in NODE)
X = C * C - 1                  # -3/4, on the loop
P = (X, C * X)
assert abs(P[1] ** 2 - P[0] ** 2 - P[0] ** 3) < 1e-9
for x in (-0.7, 0.2, 0.5):
    assert abs((C * x) ** 2 - x * x - x ** 3 - x * x * (C * C - 1 - x)) < 1e-9

ALT = ("A curve with a loop to the left of the origin that crosses itself there. A straight line of slope 1/2 passes "
       "through the crossing point, marked 2, and meets the loop in one more point at the lower left, marked 1.")


@figure("a7-hsam-multiplicity", size=(WIDE * 0.6, 2.6), alt=ALT)
def multiplicity(c):
    c.path(NODE, color="accent", width=1.2)
    c.segment((-1.3, -1.3 * C), (1.2, 1.2 * C), color="ink", width=0.8)
    c.point((0, 0), color="ink", r=2.2)
    c.point(P, color="ink", hollow=True, r=2.2)
    c.label((0, 0), "2", pos="above", size="footnotesize", gap=9)
    c.label(P, "1", pos="below", size="footnotesize", gap=7)
    c.label((1.2, 1.2 * C), "y = ax", pos="right", size="footnotesize")
    c.label((1.0, -1.42), "y^2 = x^2 + x^3", pos="right", size="footnotesize")
