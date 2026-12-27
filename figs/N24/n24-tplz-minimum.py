"""N24, Chapter 10, fig:tplz-minimum. The symbol a = 5/2 - 2 cos(theta) and the best polynomials of degree 1 and 4.

The best polynomial q with q(0) = 1 has the coefficients (T_{n+1}(a))^{-1} e_0 divided by the first of them, and
|p| = |q| on the circle. The program solves the system in exact fractions and checks q = 1 + (2/5) z for n = 1 and the least
values 21/10 and D_5/D_4.
"""

import cmath
import math
from fractions import Fraction

from mhb.figlib import FULL, figure


def best(n):
    """Coefficients of q and the least value, from the recursion for T_{n+1}(a) x = e_0 read from below."""
    d = [Fraction(1), Fraction(5, 2)]
    while len(d) < n + 2:
        d.append(Fraction(5, 2) * d[-1] - d[-2])
    q = [d[n - k] / d[n] for k in range(n + 1)]
    row = [Fraction(5, 2) * q[k] - (q[k - 1] if k else 0) - (q[k + 1] if k < n else 0) for k in range(n + 1)]
    assert row[1:] == [0] * n and row[0] == d[n + 1] / d[n]
    return q, row[0]


Q1, S1 = best(1)
Q4, S4 = best(4)
assert Q1 == [1, Fraction(2, 5)] and S1 == Fraction(21, 10) and 2 < S4 < Fraction(2002, 1000)


def a(t):
    return 2.5 - 2 * math.cos(t)


def square(q, t):
    return abs(sum(float(c) * cmath.exp(1j * k * t) for k, c in enumerate(q))) ** 2


assert abs(sum(square(Q4, 2 * math.pi * j / 64) * a(2 * math.pi * j / 64) for j in range(64)) / 64 - float(S4)) < 1e-12
assert abs(square(Q1, 0) - 1.96) < 1e-12 and 3.64 < square(Q4, 0) < 3.65

ALT = ("Four curves over the angle from -pi to pi. The symbol a has its least value 0.5 at 0 and its largest value 4.5 at "
       "both ends. The curve for degree 1 is a low hill with the height 1.96 at 0. The curve for degree 4 has the height 3.64 "
       "at 0 and is below 1 for angles whose absolute value is larger than about 1.3. The dashed curve 2/a has the height 4 "
       "at 0 and is close to the curve for degree 4.")


@figure("n24-tplz-minimum", size=(FULL * 0.85, 2.5), aspect="auto", alt=ALT)
def minimum(c):
    p = math.pi
    c.axes(-p, p, 0, 4.6, xlabel=r"\theta", ylabel="", xticks=[-p, -p / 2, 0, p / 2, p], yticks=[1, 2, 3, 4],
           xticklabels=[r"-\pi", r"-\frac{\pi}{2}", "0", r"\frac{\pi}{2}", r"\pi"], over=0.2, zero="", origin=(-p, 0))
    c.function(a, -p, p, color="series1", width=1.2)
    c.function(lambda t: square(Q1, t), -p, p, color="series2", width=1.2)
    c.function(lambda t: square(Q4, t), -p, p, color="series3", width=1.2)
    c.function(lambda t: 2 / a(t), -p, p, color="ink", width=0.8, dash="dashed")
    c.label((-2.1, a(-2.1)), "a", pos="above right", size="footnotesize", color="series1", gap=3)
    c.label((1.95, square(Q1, 1.95)), "n = 1", pos="above right", size="scriptsize", color="series2", gap=3)
    c.label((0.42, 3.05), "n = 4", pos="right", size="scriptsize", color="series3", gap=3)
