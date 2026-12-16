"""S20, Chapter 9, fig:sqc-ratio (01-sqc-squares-guess.md).

The ratio of the sum of squares P_n = 1^2 + ... + n^2 to the triangle number T_n for n = 1..10, as points (n, P_n/T_n).
They lie on the line y = (2x + 1)/3. One unit of y is drawn 1.0 high and one unit of x 0.7 wide.
"""
from fractions import Fraction

from mhb.figlib import FULL, figure

SX = 0.7
P = [sum(k * k for k in range(1, n + 1)) for n in range(1, 11)]
T = [n * (n + 1) // 2 for n in range(1, 11)]
R = [Fraction(p, t) for p, t in zip(P, T)]
assert all(r == Fraction(2 * n + 1, 3) for n, r in zip(range(1, 11), R))
assert P[-1] == 385 and T[-1] == 55


@figure("s20-sqc-ratio", size=(FULL * 0.75, 2.6), alt="Ten points for n = 1 to 10. The height of each point is the sum of the first n squares divided by the triangle number T_n: 1, 5/3, 7/3, 3 and so on up to 7. All ten points lie on one straight line, the line y = (2x + 1)/3.")
def ratio(c):
    c.segment((0, 0), (10.8 * SX, 0), color="ink", width=0.5)
    c.segment((0, 0), (0, 7.6), color="ink", width=0.5)
    for n in range(1, 11):
        c.tick((n * SX, 0), (0, 1))
        c.label((n * SX, 0), str(n), pos="below", size="footnotesize")
    for y in range(1, 8):
        c.tick((0, y), (1, 0))
        c.label((0, y), str(y), pos="left", size="footnotesize")
    c.segment((0, 1 / 3), (10.5 * SX, (2 * 10.5 + 1) / 3), color="accent", width=0.8)
    for n, r in zip(range(1, 11), R):
        c.point((n * SX, float(r)), color="ink", r=2.0)
    c.label((10.8 * SX, 0), "n", pos="right", size="footnotesize")
    c.label((0, 7.6), r"P_n / T_n", pos="above", size="footnotesize")
    c.label((6.5 * SX, 4.9), r"y = \frac{2n + 1}{3}", pos="above left", color="accent", size="footnotesize")
