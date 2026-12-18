"""C3, Chapter 1, fig:cond-opening. Two nearly parallel lines, and how far their crossing moves when one right side
changes a little.

The system is x1 + x2 = 2, x1 + 1.2 x2 = 2.2, with the solution (1, 1). When the second right side changes from
2.2 to 2.4, the crossing moves to (0, 2). The program solves both systems exactly with Fractions and checks the two
solutions and kappa_inf(A) = (2 + d)^2 / d = 24.2 for d = 0.2."""

from fractions import Fraction

from _c3 import inverse_exact, kappa_inf_exact
from mhb.figlib import WIDE, figure

D = Fraction(1, 5)
A = [[Fraction(1), Fraction(1)], [Fraction(1), 1 + D]]
X = inverse_exact(A)


def solve(b):
    return tuple(X[i][0] * b[0] + X[i][1] * b[1] for i in range(2))


S0 = solve((2, 2 + D))
S1 = solve((2, 2 + 2 * D))
assert S0 == (1, 1) and S1 == (0, 2), (S0, S1)
assert kappa_inf_exact(A) == (2 + D) ** 2 / D == Fraction(121, 5)

ALT = ("Two lines in the plane that are almost parallel: x1 + x2 = 2 in black and x1 + 1.2 x2 = 2.2 in the accent "
       "colour. They cross at (1, 1). A dashed accent line shows the second line with the right side 2.4; it crosses "
       "the black line at (0, 2).")


@figure("c3-cond-opening", size=(WIDE, 2.4), alt=ALT)
def opening(c):
    c.axes(-0.6, 2.6, -0.4, 2.5, xlabel="x_1", ylabel="x_2", xticks=[1, 2], yticks=[1],
           xticklabels=["1", ""])
    c.label((2, 0), "2", pos="below left", size="footnotesize", gap=2.6)
    x0, x1 = -0.5, 2.5
    c.curve([(x0, 2 - x0), (x1, 2 - x1)], color="ink")
    c.curve([(x0, (2.2 - x0) / 1.2), (x1, (2.2 - x1) / 1.2)], color="accent")
    c.curve([(x0, (2.4 - x0) / 1.2), (x1, (2.4 - x1) / 1.2)], color="accent", dash="dashed", width=0.8)
    c.point((1, 1), label="(1, 1)", pos="below left")
    c.point((0, 2), label="(0, 2)", pos="above right")
    c.label((1.55, 2.35), "x_1 + x_2 = 2", pos="right", size="footnotesize")
    c.label((1.55, 2.05), r"x_1 + 1.2\,x_2 = 2.2", pos="right", size="footnotesize", color="accent")
    c.label((1.55, 1.75), r"x_1 + 1.2\,x_2 = 2.4\ \text{(dashed)}", pos="right", size="footnotesize",
            color="accent")
