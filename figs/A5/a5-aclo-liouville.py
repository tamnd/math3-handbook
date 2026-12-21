"""A5, Chapter 11, fig:aclo-liouville. How fast the partial sums of Liouville's number converge.

L = sum_k 10^(-k!). With q_n = 10^(n!) and p_n/q_n the sum up to k = n, the error L - p_n/q_n is a little more
than 10^(-(n+1)!). The point for n is (log10 q_n, -log10 |L - p_n/q_n|) = (n!, about (n+1)!). An algebraic number
of degree d has |alpha - p/q| >= c/q^d, that is -log10 |alpha - p/q| <= d log10 q - log10 c, a line of slope d.
The gap (n+1)! - d n! grows without bound for each d, so the points end above every line. Exact rationals for the
errors; the program checks the coordinates and the gaps.
"""

import math
from fractions import Fraction

from mhb.figlib import figure, tint

L = sum(Fraction(1, 10 ** math.factorial(k)) for k in range(1, 7))  # the rest is below 10^(-5039)
PTS = []
for n in range(1, 5):
    p = sum(Fraction(1, 10 ** math.factorial(k)) for k in range(1, n + 1))
    err = L - p
    assert p.denominator == 10 ** math.factorial(n) or n == 1 and p == Fraction(1, 10)
    y = -math.log10(float(err)) if n < 3 else math.factorial(n + 1) - math.log10(float(err * 10 ** math.factorial(n + 1)))
    assert abs(y - math.factorial(n + 1)) < 1e-3
    PTS.append((math.factorial(n), y))
assert [round(y) for _, y in PTS] == [2, 6, 24, 120]
GAP = {(n, d): math.factorial(n + 1) - d * math.factorial(n) for n in range(1, 5) for d in (2, 3, 4)}
assert GAP[(3, 2)] == 12 and GAP[(3, 4)] == 0 and GAP[(4, 4)] == 24 and GAP[(4, 2)] == 72

ALT = ("Axes with log10 q from 0 to 26 across and minus log10 of the error from 0 to 125 up. Three lines through the "
       "origin with slopes 2, 3 and 4 are drawn in grey. Four points mark the partial sums: (1, 2), (2, 6), (6, 24) "
       "and (24, 120). The last point lies far above all three lines, which reach only 48, 72 and 96 at 24.")


@figure("a5-aclo-liouville", size=(4.6, 2.7), aspect="auto", alt=ALT)
def liouville(c):
    c.axes(0, 26, 0, 125, xlabel=r"\log_{10} q_n", ylabel=r"-\log_{10}|L - p_n/q_n|", xticks=[1, 2, 6, 24],
           yticks=[24, 48, 72, 96, 120], over=1.5)
    for d, col in zip((2, 3, 4), ("muted", tint("ink", 0.45), "ink")):
        c.segment((0, 0), (26, 26 * d), color=col, width=0.6, dash="dashed")
        c.label((26, 26 * d), rf"d = {d}", pos="right", size="footnotesize", color=col)
    for n, (x, y) in enumerate(PTS, start=1):
        lab = {3: r"n = 3", 4: r"n = 4"}.get(n)
        c.point((x, y), lab, pos={2: "above left", 3: "above left", 4: "above left"}.get(n, "auto"), color="accent",
                size="footnotesize")
    # the label of the first two points sits above the line d = 4, clear of the y axis
    c.label((1.65, 16), r"n = 1, 2", pos="center", size="footnotesize", color="accent")
    c.view(-4, 31, -12, 138)
