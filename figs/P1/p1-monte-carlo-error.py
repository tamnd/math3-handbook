"""P1, Chapter 13, fig:monte-carlo-error. The error of the Monte Carlo estimate of E[e^U] = e - 1 for U uniform on
(0, 1), against the number n of samples, on logarithmic scales in base 10.

The standard deviation of e^U is sigma = sqrt((e^2 - 1)/2 - (e - 1)^2) = 0.4920. For each n = 10, 20, 50, ...,
10^6 the program runs 200 independent estimates, from numpy's default generator with the seed 13, and plots the root
mean square error (dots). The line is sigma / sqrt(n), of slope -1/2: ten times more samples give one more correct
digit only for each factor 100. The grey path is the error |estimate - (e - 1)| of one long run, as n grows. The
program checks that each root mean square error is within 25 percent of sigma / sqrt(n).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

TRUE = math.e - 1
SIGMA = math.sqrt((math.e ** 2 - 1) / 2 - TRUE ** 2)
assert abs(SIGMA - 0.4920) < 5e-5
RNG = np.random.default_rng(13)
NS = [int(m * 10 ** k) for k in range(1, 7) for m in (1, 2, 5) if m * 10 ** k <= 10 ** 6]
RMS = []
for n in NS:
    reps = 200 if n <= 10 ** 5 else 40
    est = np.array([np.exp(RNG.random(n)).mean() for _ in range(reps)])
    RMS.append(math.sqrt(((est - TRUE) ** 2).mean()))
for n, r in zip(NS, RMS):
    assert abs(r / (SIGMA / math.sqrt(n)) - 1) < 0.25, (n, r)
RUN = np.cumsum(np.exp(RNG.random(10 ** 6))) / np.arange(1, 10 ** 6 + 1)
KS = np.unique(np.round(np.logspace(1, 6, 300)).astype(int))
ONE = [(math.log10(k), math.log10(max(abs(RUN[k - 1] - TRUE), 1e-7))) for k in KS]

ALT = ("A plot on logarithmic axes, n from 10 to a million across and the error from about 0.2 down to 0.00001. "
       "A straight falling line of slope -1/2 with dots on it, and a jagged grey path that wanders around the line "
       "and dips far below it at a few places.")


@figure("p1-monte-carlo-error", size=(FULL, 2.4), aspect="auto", alt=ALT)
def mc_error(c):
    c.axes(1, 6.2, -5.2, 0, xlabel="n", ylabel="", xticks=[1, 2, 3, 4, 5, 6],
           xticklabels=[r"10", r"10^2", r"10^3", r"10^4", r"10^5", r"10^6"], yticks=[-5, -4, -3, -2, -1],
           yticklabels=[r"10^{-5}", r"10^{-4}", r"10^{-3}", r"10^{-2}", r"10^{-1}"], origin=(1, -5.2), zero="",
           over=0.0)
    c.path([(x, y) for x, y in ONE if y > -5.2], color="muted", width=style.CONSTR)
    c.path([(1, math.log10(SIGMA / math.sqrt(10))), (6.2, math.log10(SIGMA / math.sqrt(10 ** 6.2)))],
           color="accent", width=style.CURVE)
    for n, r in zip(NS, RMS):
        c.point((math.log10(n), math.log10(r)), color="ink", r=1.5)
    c.label((4.6, -2.05), r"\sigma/\sqrt{n}", pos="above right", color="accent", size="footnotesize")
