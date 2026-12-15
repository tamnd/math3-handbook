"""S21, Chapter 6, fig:inx-ratio (04-inx-derange.md).

The fraction D_n / n! of the arrangements of n objects that are derangements, for n = 1 to 10, with the line at
1/e. The values are 0, 1/2, 1/3, 3/8, 11/30, ... and from n = 6 on they are within 0.0002 of 1/e.
"""
import math
from fractions import Fraction

from mhb.figlib import FULL, figure


def frac(n):
    return sum(Fraction((-1) ** k, math.factorial(k)) for k in range(n + 1))


D = [math.factorial(n) * frac(n) for n in range(11)]
assert [int(d) for d in D[1:9]] == [0, 1, 2, 9, 44, 265, 1854, 14833]
assert all(abs(float(frac(n)) - 1 / math.e) < 0.0002 for n in range(6, 11))
assert abs(float(frac(5)) - 1 / math.e) > 0.0002
S = 10  # one unit of fraction is S units of height


@figure("s21-inx-ratio", size=(FULL * 0.8, 2.3), aspect="auto", alt="Axes with n from 1 to 10 and the fraction from 0 to 0.6. Dots at 0 for n = 1, 0.5 for n = 2, 0.333 for n = 3, 0.375 for n = 4, 0.367 for n = 5, and then dots that lie on a dashed horizontal line at 1 over e, about 0.368.")
def ratio(c):
    c.axes(0, 10.4, 0, 6, xlabel="n", ylabel="", xticks=range(1, 11), yticks=[0, 1, 2, 3, 4, 5, 6],
           yticklabels=["0", "0.1", "0.2", "0.3", "0.4", "0.5", "0.6"], zero="")
    c.segment((0, S / math.e), (10.4, S / math.e), color="muted", dash="dashed")
    c.label((10.4, S / math.e), "\\frac{1}{e}", pos="right", color="muted")
    for n in range(1, 11):
        c.point((n, S * float(frac(n))), color="accent", r=2.0)
