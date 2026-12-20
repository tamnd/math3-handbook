"""P3, Chapter 7, fig:lind-condition. Lindeberg's sum L_n(eps) for the cycle array and for the rare values.

For the cycle array the term k is (I_k - 1/k)/s_n, where |I_k - 1/k| is 1 - 1/k with the probability 1/k and 1/k
otherwise, so L_n(eps) is the sum of the squares of the values above eps s_n, times their probabilities, over s_n^2.
The program sums with cumulative sums, for n = 10^2, 10^4, 10^6, and draws L_n against eps in (0, 1] in panel (a).
Panel (b) draws L_n(eps) = 1 - floor(eps sqrt n)/n for the rare values Y_k = +-k with the probability 1/(2k^2) each,
for n = 10^2 and 10^4. The program checks the values of the table of sec:lind-condition.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


class Cycles:
    def __init__(self, n):
        k = np.arange(1, n + 1, dtype=float)
        self.a = 1 - 1 / k
        self.b = 1 / k
        self.ca = np.cumsum(self.a**2 / k)
        self.cb = np.cumsum(self.b**2 * (1 - 1 / k))
        self.s2 = float(np.sum(1 / k - 1 / k**2))

    def L(self, eps):
        c = eps * math.sqrt(self.s2)
        i = int(np.searchsorted(self.a, c, side="right"))
        upper = float(self.ca[-1] - (self.ca[i - 1] if i > 0 else 0.0))
        j = int(np.searchsorted(-self.b, -c, side="left"))
        lower = float(self.cb[j - 1]) if j > 0 else 0.0
        return (upper + lower) / self.s2


def rare(n, eps):
    return 1 - math.floor(eps * math.sqrt(n)) / n


CYC = {n: Cycles(n) for n in (10**2, 10**4, 10**6)}
assert round(Cycles(10).L(0.5), 4) == 0.654 and round(Cycles(10).L(0.2), 4) == 0.9229
assert round(CYC[100].L(0.5), 4) == 0.4659 and round(CYC[100].L(0.2), 4) == 0.9133
assert round(CYC[10**4].L(0.2), 4) == 0.9303 and CYC[10**4].L(0.5) == 0
assert round(rare(100, 0.1), 4) == 0.99 and round(rare(10**4, 0.1), 4) == 0.999
EPS = [j / 400 for j in range(1, 401)]
for n, cy in CYC.items():
    s = math.sqrt(cy.s2)
    assert cy.L(1 / s + 1e-9) == 0 and cy.L(0.9 / s) > 0

ALT = ("Two panels over eps from 0 to 1. (a) Three falling curves for the cycles that start near 1 and drop to 0 "
       "at eps about 0.53, 0.35 and 0.28 for n = 100, 10^4 and 10^6. (b) Two staircases for the rare values that "
       "stay between 0.9 and 1: the one for n = 100 falls to 0.9, and the one for n = 10^4 stays above 0.99.")


def path(f, xs):
    return [(x, f(x)) for x in xs]


@figure("p3-lind-condition", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def condition(a, b):
    a.axes(0, 1, 0, 1.05, xlabel=r"\varepsilon", ylabel="", xticks=[0.25, 0.5, 0.75, 1], yticks=[0.5, 1],
           origin=(0, 0), over=0.05)
    for (n, cy), col in zip(CYC.items(), ("series1", "series2", "series3")):
        a.polyline(path(cy.L, EPS), color=col, width=0.8)
    a.label((0.55, 0.3), r"n = 10^2", pos="right", size="footnotesize", color="series1")
    a.label((0.36, 0.45), r"10^4", pos="right", size="footnotesize", color="series2")
    a.label((0.12, 0.3), r"10^6", pos="right", size="footnotesize", color="series3")
    a.caption = "the cycles"
    b.axes(0, 1, 0.88, 1.005, xlabel=r"\varepsilon", ylabel="", xticks=[0.25, 0.5, 0.75, 1],
           yticks=[0.9, 0.95, 1], origin=(0, 0.88), over=0.05)
    for n, col in ((100, "series1"), (10**4, "series2")):
        b.polyline(path(lambda e, n=n: rare(n, e), EPS), color=col, width=0.8)
    b.label((0.5, 0.95), r"n = 10^2", pos="below", size="footnotesize", color="series1")
    b.label((0.5, 0.995), r"n = 10^4", pos="below", size="footnotesize", color="series2")
    b.caption = "the rare values"
