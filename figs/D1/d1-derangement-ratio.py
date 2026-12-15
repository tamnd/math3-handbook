"""D1, Chapter 5, fig:ie-ratio. The proportion D_n/n! of derangements among the permutations of [n], for n = 1 to 10.

The values 0, 1/2, 1/3, 3/8, 11/30, 53/144, ... are the partial sums of the series of e^{-1}, so they jump above and
below the line 1/e = 0.3679 and close in on it. The method: the program computes D_n by the recurrence
D_n = n D_{n-1} + (-1)^n, checks D_n against a brute force count for n <= 7, checks D_n/n! against the partial sum
of (-1)^k/k!, and checks the alternation and the bound |D_n/n! - 1/e| < 1/(n+1)!.
"""

import math
from fractions import Fraction
from itertools import permutations

from mhb.figlib import WIDE, figure, style

N = 10
D = [1]
for n in range(1, N + 1):
    D.append(n * D[-1] + (-1) ** n)
for n in range(1, 8):
    assert D[n] == sum(1 for p in permutations(range(n)) if all(p[i] != i for i in range(n)))
RATIO = [Fraction(D[n], math.factorial(n)) for n in range(N + 1)]
for n in range(N + 1):
    assert RATIO[n] == sum(Fraction((-1) ** k, math.factorial(k)) for k in range(n + 1))
    assert abs(float(RATIO[n]) - math.exp(-1)) < 1 / math.factorial(n + 1)
    if n >= 1:
        assert (RATIO[n] > math.exp(-1)) == (n % 2 == 0)

ALT = ("Points at n = 1 to 10 for the proportion of derangements, joined by thin lines: 0, 0.5, 0.33, 0.375, 0.367, "
       "and then so close to the dashed line at 1/e, about 0.368, that they lie on it.")


@figure("d1-derangement-ratio", size=(WIDE, 2.0), aspect="auto", alt=ALT)
def ratio(c):
    c.axes(0, 10.8, 0, 0.6, xlabel="n", ylabel="", xticks=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
           yticks=[0.25, 0.5], yticklabels=["0.25", "0.5"])
    c.segment((0, math.exp(-1)), (10.5, math.exp(-1)), color="muted", width=style.CTRL, dash="dashed")
    c.label((10.5, math.exp(-1)), r"1/e", pos="above", size="footnotesize")
    pts = [(n, float(RATIO[n])) for n in range(1, N + 1)]
    c.polyline(pts, color="accent", width=style.CTRL)
    for p in pts:
        c.point(p, color="accent", r=1.5)
    c.label(pts[1], r"\tfrac12", pos="above", size="footnotesize")
    c.label((0.2, 0.6), r"D_n / n!", pos="right", size="footnotesize")
