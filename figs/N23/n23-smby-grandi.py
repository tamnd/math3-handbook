"""N23, Chapter 3, fig:smby-grandi. Four ways to give 1 - 1 + 1 - 1 + ... a sum.

The partial sums s_n are 1 and 0 in turn. The program computes for n = 0, ..., 20 the Cesaro means, the binomial means
2^(-n) sum C(n, k) s_k, and the power series sum (-x)^k = 1/(1 + x) at x = 1 - 1/(n + 1) = n/(n + 1), which is
(n + 1)/(2n + 1). It checks that the binomial means are 1/2 for n >= 1, that the Cesaro mean is (n + 2)/(2n + 2) for
even n and 1/2 for odd n, and that the formula of the power series agrees with a long partial sum of the series.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure

N = 20
S = [1 if n % 2 == 0 else 0 for n in range(N + 1)]
MEANS = [Fraction(sum(S[: n + 1]), n + 1) for n in range(N + 1)]
BINOMIAL = [Fraction(sum(math.comb(n, k) * S[k] for k in range(n + 1)), 2**n) for n in range(N + 1)]

HALF = Fraction(1, 2)
assert BINOMIAL[0] == 1 and all(v == HALF for v in BINOMIAL[1:])
assert all(m == (Fraction(n + 2, 2 * n + 2) if n % 2 == 0 else HALF) for n, m in enumerate(MEANS))


def power(n):
    return (n + 1) / (2 * n + 1)


for _n in (1, 5, 20):
    _x = _n / (_n + 1)
    assert abs(math.fsum((-_x) ** k for k in range(2000)) - power(_n)) < 1e-12

ALT = ("A picture over n from 0 to 20. Hollow circles jump between the heights 1 and 0. Dots start at 1 and come close "
       "to the height 1/2, on it for each odd n and a little above it for each even n. Squares lie on the height 1/2 from "
       "n = 1 on. A smooth curve falls from 1 toward 1/2.")


@figure("n23-smby-grandi", size=(FULL * 0.85, 2.3), aspect="auto", alt=ALT)
def grandi(c):
    c.axes(-0.7, 20.6, -0.1, 1.08, xlabel="n", ylabel="", xticks=[0, 5, 10, 15, 20], yticks=[0, 0.5, 1],
           yticklabels=["0", r"\tfrac12", "1"], over=0.05, zero="", origin=(-0.7, -0.1))
    c.segment((-0.7, 0.5), (20.6, 0.5), color="muted", width=0.5, dash="dashed")
    c.curve([(i / 10, power(i / 10)) for i in range(10 * N + 1)], color="series3", width=1.0)
    for n in range(1, N + 1):
        c.polygon([(n - 0.17, 0.476), (n + 0.17, 0.476), (n + 0.17, 0.524), (n - 0.17, 0.524)], fill="white",
                  color="series2", width=0.7)
    c.points([(n, float(m)) for n, m in enumerate(MEANS)], color="series1", r=1.5)
    c.points([(n, s) for n, s in enumerate(S)], color="ink", hollow=True, r=1.9)
