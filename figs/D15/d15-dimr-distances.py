"""D15, Chapter 7, fig:dimr-distances. The 1000 points of the opening (sets of 50 coordinates of {0, ..., 9999}, from
PCG(2026, 7) of Go) and a Gaussian matrix with k rows from PCG(2026, k), for k = 50, 100, 200, 500, 1000 and 2000.
For each k: the largest change of a distance over all 499500 pairs, and the 90% quantile of the changes. These values
come from the Go program in examples/D15/dimred (TestDistancesFigure pins them).

The curve is the exact 90% level for one pair: the t with P(k(1 - t)^2 <= Y <= k(1 + t)^2) = 0.9 for Y ~ chi^2(k).
For even k, P(Y <= y) = P(Poisson(y/2) >= k/2). The program checks that the curve lies within 0.005 of each
quantile of the run.
"""

import math

from mhb.figlib import figure, style

RUN = {50: (0.4906, 0.1682), 100: (0.4146, 0.1165), 200: (0.2375, 0.0817), 500: (0.1500, 0.0519),
       1000: (0.1121, 0.0364), 2000: (0.0746, 0.0260)}


def chi_cdf(k, y):
    """P(Y <= y) for Y ~ chi^2(k), k even: the Poisson tail P(N >= k/2) with N ~ Poisson(y/2)."""
    lam = y / 2
    terms = [j * math.log(lam) - lam - math.lgamma(j + 1) for j in range(k // 2)]
    m = max(terms)
    below = math.exp(m) * sum(math.exp(t - m) for t in terms)
    return 1 - below


def level(k, share=0.9):
    lo, hi = 0.0, 0.99
    for _ in range(60):
        t = (lo + hi) / 2
        p = chi_cdf(k, k * (1 + t) ** 2) - chi_cdf(k, k * (1 - t) ** 2)
        lo, hi = (t, hi) if p < share else (lo, t)
    return (lo + hi) / 2


for k, (_, q) in RUN.items():
    assert abs(level(k) - q) < 0.005, (k, level(k), q)
KS = [round(50 * (2000 / 50) ** (i / 60)) // 2 * 2 for i in range(61)]
CURVE = [(math.log10(k), level(k)) for k in KS]
assert abs(level(50) - 0.1642) < 5e-5 and abs(level(2000) - 0.0260) < 5e-5

ALT = ("A plot of the change of distances against the number k of rows, from 50 to 2000 on a logarithmic scale. "
       "Six dots show the largest change over all pairs: about 0.49 at 50 rows, 0.41 at 100, 0.24 at 200, 0.15 at "
       "500, 0.11 at 1000 and 0.07 at 2000. Six circles show the 90 percent level of the changes, from 0.17 at 50 "
       "rows down to 0.03 at 2000. A curve through the circles gives the exact 90 percent level for one pair.")

XT = [50, 100, 200, 500, 1000, 2000]


@figure("d15-dimr-distances", size=(4.55, 2.8), aspect="auto", alt=ALT)
def draw(c):
    x0, x1 = math.log10(40), math.log10(2500)
    c.axes(x0, x1, 0, 0.5, xlabel="k", ylabel="", xticks=[math.log10(k) for k in XT],
           xticklabels=[str(k) for k in XT], yticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5],
           yticklabels=["0", "0.1", "0.2", "0.3", "0.4", "0.5"], origin=(x0, 0), zero="", over=0.06)
    c.curve(CURVE, color="series1", width=style.CURVE)
    for k, (m, q) in RUN.items():
        c.point((math.log10(k), m), color="ink", r=1.9)
        c.point((math.log10(k), q), color="series1", hollow=True, r=1.9)
