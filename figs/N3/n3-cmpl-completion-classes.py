"""N3, Chapter 3, fig:cmpl-completion-classes.

Two equivalent Cauchy sequences of rationals: a_n, the decimal approximation of the square root of 2 from below with
n - 1 digits after the point, and b_n = a_n + 10^-(n-1) from above. They are drawn against n, with the dashed line at
the height of the square root of 2. The gap b_n - a_n tends to 0, so the two sequences are equivalent and define one
point of the completion.

The method: exact integer arithmetic gives a_n; the program checks a_n^2 < 2 < b_n^2 and b_n - a_n = 10^-(n-1).
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure

A = [Fraction(math.isqrt(2 * 10 ** (2 * n)), 10 ** n) for n in range(7)]
B = [a + Fraction(1, 10 ** n) for n, a in enumerate(A)]
for n in range(7):
    assert A[n] ** 2 < 2 < B[n] ** 2 and B[n] - A[n] == Fraction(1, 10 ** n)
ALT = ("Axes with n from 1 to 7 and heights from 1 to 2. Filled dots for a_n rise from 1 to 1.4 and then lie on a "
       "dashed line at the square root of 2. Rings for b_n fall from 2 to 1.5 and then lie on the same line. From n "
       "= 3 on each dot lies inside its ring. The vertical gaps between the dot and the ring at each n shrink to "
       "nothing.")


@figure("n3-cmpl-completion-classes", size=(FULL, 2.0), alt=ALT)
def classes(c):
    c.view(-0.2, 7.9, 0.72, 2.2)
    c.axes(0, 7.3, 0.85, 2.05, xticks=range(1, 8), yticks=(1, 1.5, 2), origin=(0, 0.85), zero="", xlabel="n",
           ylabel="", over=0.15)
    c.line((0, math.sqrt(2)), (7.3, math.sqrt(2)), color="muted", dash="dashed")
    c.label((7.3, math.sqrt(2)), r"\sqrt2", pos="above right", size="footnotesize")
    for n in range(7):
        c.segment((n + 1, float(A[n])), (n + 1, float(B[n])), color="muted", width=0.5)
        # the ring first and larger, so that the dot shows inside it where the two heights nearly agree
        c.point((n + 1, float(B[n])), color="series2", r=2.4, hollow=True)
        c.point((n + 1, float(A[n])), color="series1", r=1.2)
    c.label((1, float(A[0])), "a_1", pos="right", size="footnotesize", color="series1")
    c.label((1, float(B[0])), "b_1", pos="right", size="footnotesize", color="series2")
    c.label((2, float(A[1])), "a_2", pos="below right", size="footnotesize", color="series1")
    c.label((2, float(B[1])), "b_2", pos="above right", size="footnotesize", color="series2")
