"""C9, Chapter 5, fig:rsac-convergents. The first eight convergents of e/N = 588695/1032247.

The dots are log10 |e/N - p_i/q_i| and the second line is log10 1/(2 q_i^2). The program asserts the convergents and
that the convergent 4/7 = k/d comes at i = 3.
"""

from fractions import Fraction
from math import log10

from mhb.figlib import figure, style

E, N = 588695, 1032247


def convergents(a, b, n):
    h1, h0, k1, k0 = 1, 0, 0, 1
    out = []
    while b and len(out) < n:
        q, r = divmod(a, b)
        h1, h0 = q * h1 + h0, h1
        k1, k0 = q * k1 + k0, k1
        out.append(Fraction(h1, k1) if k1 else None)
        a, b = b, r
    return out


CONV = convergents(E, N, 8)
assert [(c.numerator, c.denominator) for c in CONV] == [(0, 1), (1, 1), (1, 2), (4, 7), (69, 121), (73, 128),
                                                        (507, 889), (580, 1017)]
assert CONV[3] == Fraction(4, 7)
X = Fraction(E, N)
DIST = [log10(abs(X - c)) for c in CONV]
BOUND = [log10(1 / (2 * c.denominator ** 2)) for c in CONV]
assert abs(X - CONV[3]) == Fraction(8123, 7 * N)
assert -7 < min(DIST) and max(DIST) < 0

ALT = ("Eight dots over i from 0 to 7 on a logarithmic vertical scale, for the distance from e over N to its "
       "convergents. A dashed line shows the bound 1 over 2 q i squared. The dots fall from about 10 to the minus "
       "0.2 to about 10 to the minus 6.4. The dot at i = 3, labeled 4/7, is marked.")


@figure("c9-rsac-convergents", size=(4.6, 2.5), aspect="auto", alt=ALT)
def conv(c):
    c.axes(0, 7.4, -7, 0.3, xlabel="i", ylabel="", xticks=range(8), yticks=(-6, -4, -2, 0),
           yticklabels=("10^{-6}", "10^{-4}", "10^{-2}", "1"), origin=(0, -7), zero="", over=0.2)
    c.path(list(zip(range(8), BOUND)), color="series2", width=style.VECTOR, dash="dashed")
    c.path(list(zip(range(8), DIST)), color="series1", width=style.CTRL)
    for i, y in enumerate(DIST):
        c.point((i, y), color="series1", r=1.8)
    c.point((3, DIST[3]), color="ink", r=2.8, hollow=True)
    c.label((3, DIST[3]), "4/7", pos="below left", size="footnotesize", gap=5)
    c.label((5.5, BOUND[5]), r"\frac{1}{2q_i^2}", pos="above right", color="series2", size="footnotesize", gap=4)
    c.label((1.0, DIST[1]), r"|e/N - p_i/q_i|", pos="above right", color="series1", size="footnotesize", gap=4)
