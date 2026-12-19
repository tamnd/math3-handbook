"""T4, Chapter 1, fig:cubc-chord-tangent. The chord-and-tangent rule on y^2 = x^3 + 17.

The line through P = (-2, 3) and Q = (-1, 4) is y = x + 5. It meets the curve where x^3 - x^2 - 10x - 8 = 0, that is
(x + 2)(x + 1)(x - 4) = 0, so P * Q = (4, 9) and P + Q = (4, -9). The program checks this with integers.
"""

import math

from mhb.figlib import WIDE, figure


def on(x, y):
    return y * y == x ** 3 + 17


P, Q, R = (-2, 3), (-1, 4), (4, 9)
assert on(*P) and on(*Q) and on(*R) and on(R[0], -R[1])
for x, y in (P, Q, R):
    assert y == x + 5
# x^3 + 17 - (x + 5)^2 = x^3 - x^2 - 10x - 8, whose roots sum to 1
assert P[0] + Q[0] + R[0] == 1
X0 = -(17 ** (1 / 3))

ALT = ("The curve y^2 = x^3 + 17, one piece that starts near x = -2.6 on the x-axis and opens to the right. The line "
       "y = x + 5 passes through P = (-2, 3) and Q = (-1, 4) and meets the curve a third time at P * Q = (4, 9). A "
       "dashed vertical line through (4, 9), marked with an arrow towards O at the top, meets the curve again at "
       "P + Q = (4, -9).")


@figure("t4-cubc-chord-tangent", size=(WIDE, 3.2), aspect="auto", alt=ALT)
def plot(c):
    c.axes(-3.2, 5.2, -11.5, 11.5, xlabel="x", ylabel="y", xticks=[-2, 2, 4], yticks=[-9, 9], over=0.3)
    xs = [X0 + (4.75 - X0) * (i / 300) ** 2 for i in range(301)]
    up = [(x, math.sqrt(max(x ** 3 + 17, 0))) for x in xs]
    c.curve([(x, -y) for x, y in reversed(up)] + up, color="accent")
    c.segment((-3.0, 2.0), (4.8, 9.8), color="ink", width=0.7)
    c.segment((4, -10.6), (4, -1.5), color="muted", width=0.6, dash="dashed")
    c.arrow((4, 0), (4, 11.3), color="muted", width=0.6, dash="dashed")
    c.label((4, 11.3), r"\text{to } O", pos="left", color="muted", size="footnotesize")
    c.point(P, r"P", pos="above left", color="ink", size="footnotesize")
    c.point(Q, r"Q", pos="above left", color="ink", size="footnotesize")
    c.point(R, r"P * Q", pos="above left", color="ink", size="footnotesize")
    c.point((4, -9), r"P + Q", pos="below left", color="accent", size="footnotesize")
