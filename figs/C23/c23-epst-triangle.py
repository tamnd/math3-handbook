"""C23, Chapter 5, fig:epst-triangle. The exact law P_k = P(T = k) of the final size for n = 60 susceptible people,
one infected person and exponential infectious times of mean 1, for R0 = lambda = 0.8, 1.5 and 3, on a log scale.

The program solves the triangular system of thm:epst-final-law in exact rational arithmetic, as the Go program
ExactLaw does, and checks the sum 1, the values P_0 = 1/(1 + R0), and the means 2.422, 12.525 and 37.045 that
TestSixty prints.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure

N = 60


def law(lam):
    p = []
    for l in range(N + 1):
        w = 1 + lam * Fraction(N - l, N)  # 1 / phi(lambda (n - l)/n)
        s = Fraction(math.comb(N, l))
        for k in range(l):
            s -= math.comb(N - k, l - k) * p[k] * w ** (k + 1)
        p.append(s / w ** (l + 1))
    return p


CASES = ((Fraction(4, 5), "series1", "R_0 = 0.8", 2.422), (Fraction(3, 2), "series2", "R_0 = 1.5", 12.525),
         (Fraction(3), "series3", "R_0 = 3", 37.045))
LAWS = {}
for lam, _, _, mean in CASES:
    p = law(lam)
    assert sum(p) == 1 and min(p) >= 0 and p[0] == 1 / (1 + lam)
    assert abs(float(sum(k * x for k, x in enumerate(p))) - mean) < 5e-4
    LAWS[lam] = [math.log10(float(x)) for x in p]

ALT = ("The logarithm of P(T = k) against k from 0 to 60, for three values of R0. For R0 = 0.8 the curve falls "
       "steadily from 0.56 at k = 0 to about 10 to the power -13 at k = 60. For R0 = 1.5 it falls more slowly and "
       "flattens out near 10 to the power -3. For R0 = 3 the curve falls to a low point near k = 20 and rises again "
       "to a hump near k = 55, where a large outbreak ends.")


@figure("c23-epst-triangle", size=(0.8 * FULL, 2.5), aspect="auto", alt=ALT)
def triangle(c):
    c.axes(0, 62, -14, 0, xlabel="k", ylabel="P_k", xticks=[10, 20, 30, 40, 50, 60], yticks=[-12, -8, -4, 0],
           yticklabels=["10^{-12}", "10^{-8}", "10^{-4}", "1"], over=0.6, origin=(0, -14), zero="")
    for lam, col, name, _ in CASES:
        c.curve([(k, y) for k, y in enumerate(LAWS[lam])], color=col)
    c.label((40, LAWS[CASES[0][0]][40]), CASES[0][2], pos="below left", size="footnotesize", color="series1")
    c.label((30, LAWS[CASES[1][0]][30]), CASES[1][2], pos="above", size="footnotesize", color="series2")
    c.label((55, LAWS[CASES[2][0]][55]), CASES[2][2], pos="above", size="footnotesize", color="series3")
