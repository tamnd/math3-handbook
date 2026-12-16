"""P2, Chapter 12, fig:nlm-sandwich (09-nlm-robustness.md). Coverage of the slope interval under unequal variances.

The method: numpy seed 3. For n = 10, 20, 40, 80, 160, 320 in this order, the design is x_i = (i - 0.5)/n, and 4000
data sets Y = 1 + 2x + e are drawn with e_i normal of sd 0.1 + 2 x_i^2. The classical interval is
b_1 -+ t_{n-2,0.025} s sqrt(G_11), and the sandwich interval is b_1 -+ 1.96 sqrt(V_11) with the sandwich V of
prop:nlm-sandwich (no correction for the hat values). The program checks the t points by integration, that the
classical coverage lies between 0.86 and 0.91 for every n, that the sandwich is below it at n = 10, and that the
sandwich coverage is above 0.92 at n = 320.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

NS = [10, 20, 40, 80, 160, 320]
TQ = {8: 2.3060, 18: 2.1009, 38: 2.0244, 78: 1.9908, 158: 1.9751, 318: 1.9674}


def tdens(u, k):
    return np.exp(math.lgamma((k + 1) / 2) - math.lgamma(k / 2) - 0.5 * math.log(k * math.pi)
                    - (k + 1) / 2 * np.log1p(u * u / k))


for k, t in TQ.items():
    g = np.linspace(t, 300, 300001)
    assert abs(np.trapezoid(tdens(g, k), g) - 0.025) < 2e-4

RNG = np.random.default_rng(3)
CLASSIC, SAND = [], []
for n in NS:
    x = (np.arange(1, n + 1) - 0.5) / n
    X = np.column_stack([np.ones(n), x])
    G = np.linalg.inv(X.T @ X)
    R = G @ X.T
    Y = (1 + 2 * x)[None, :] + RNG.normal(0, 1, (4000, n)) * (0.1 + 2 * x ** 2)[None, :]
    Bs = Y @ R.T
    Es = Y - Bs @ X.T
    s2 = (Es ** 2).sum(1) / (n - 2)
    se_c = np.sqrt(s2 * G[1, 1])
    se_s = np.sqrt((Es ** 2) @ (R[1] ** 2))
    CLASSIC.append(float(np.mean(np.abs(Bs[:, 1] - 2) <= TQ[n - 2] * se_c)))
    SAND.append(float(np.mean(np.abs(Bs[:, 1] - 2) <= 1.96 * se_s)))
assert all(0.86 <= c <= 0.91 for c in CLASSIC)
assert SAND[0] < CLASSIC[0] and SAND[-1] > 0.92 and SAND[-1] > SAND[0] + 0.05
ALT = ("Two lines of coverage against the sample size from 10 to 320 on a doubling scale. The classical line stays "
       "flat near 0.89. The sandwich line starts lower, near 0.78, crosses the classical one between n = 20 and 40, and "
       "approaches the dashed line at 0.95.")


@figure("p2-nlm-sandwich", size=(FULL, 2.1), aspect="auto", alt=ALT)
def sandwich(a):
    a.axes(0, 5.3, 0.75, 1.0, xlabel="n", ylabel="", xticks=[0, 1, 2, 3, 4, 5],
           xticklabels=[str(n) for n in NS], yticks=[0.8, 0.85, 0.9, 0.95, 1.0], origin=(0, 0.75), zero="", over=0.015)
    a.segment((0, 0.95), (5.3, 0.95), color="muted", width=style.CTRL, dash="dashed")
    for i, (cov, col, name) in enumerate(((CLASSIC, "series1", "classical"), (SAND, "series2", "sandwich"))):
        pts = list(zip(range(6), cov))
        a.polyline(pts, color=col, width=style.CURVE, dash=style.SERIES_DASH[i])
        for p in pts:
            a.point(p, color=col, r=1.6)
        a.label((5, cov[-1]), rf"\text{{{name}}}", pos="right", size="footnotesize", color=col)
