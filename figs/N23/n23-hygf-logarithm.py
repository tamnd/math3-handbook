"""N23, Chapter 7, fig:hygf-logarithm. K(k) near k = 1, against x = -log10(1 - k).

K(k) = pi/(2 M(1, k')) with the arithmetic-geometric mean M and k' = sqrt(1 - k^2).
"""

import math

from mhb.figlib import FULL, figure


def comp(x):
    """k' for 1 - k = 10^(-x)."""
    e = 10.0 ** -x
    return math.sqrt(e * (2 - e))


def ell(x):
    a, b = 1.0, comp(x)
    while abs(a - b) > 1e-15 * a:
        a, b = (a + b) / 2, math.sqrt(a * b)
    return math.pi / (2 * a)


def main(x):
    return math.log(4 / comp(x))


def six(x):
    k2, t, s = (1 - 10.0 ** -x) ** 2, 1.0, 0.0
    for n in range(6):
        s += t
        t *= ((n + 0.5) / (n + 1)) ** 2 * k2
    return math.pi / 2 * s


X0 = -math.log10(0.5)
assert abs(ell(X0) - 1.6857503548) < 1e-9
assert all(main(X0 + i * 0.01) < ell(X0 + i * 0.01) for i in range(470))
assert 0 < ell(3) - main(3) < 2e-3 * ell(3) and six(5) < 2.56

ALT = ("Three curves over the scale from 0.3 to 5. The thick curve starts at 1.69 and goes up to 6.80, almost as a straight "
       "line. A dashed curve starts a little below it and is the same line from about 1.5 on. The third curve leaves the "
       "thick one near 1 and stays below 2.6.")


@figure("n23-hygf-logarithm", size=(FULL * 0.85, 2.5), aspect="auto", alt=ALT)
def logarithm(c):
    c.axes(0, 5, 0, 7, xlabel="", ylabel="", xticks=[0, 1, 2, 3, 4, 5], yticks=[0, 2, 4, 6], over=0.25, zero="")
    c.function(six, X0, 5, color="series3", width=1.2)
    c.function(ell, X0, 5, color="series1", width=1.9)
    c.function(main, X0, 5, color="series2", width=1.0, dash="dashed")
    c.label((5.25, 0), r"-\log_{10}(1 - k)", pos="above", size="scriptsize", gap=5)
    c.label((3.2, ell(3.2)), "K(k)", pos="above left", size="small", color="series1", gap=3)
    c.label((X0 + 0.02, main(X0)), r"\ln \frac{4}{k'}", pos="below right", size="small", color="series2", gap=8)
    c.label((4.2, six(4.2)), r"n \le 5", pos="above", size="scriptsize", color="series3", gap=3)
