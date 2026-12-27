"""P7, Chapter 9, fig:mltp-dependence. The law of the false discovery proportion of the rule of Benjamini and Hochberg with
q = 0.05, for 100 tests on one side with 80 true hypotheses and 20 effects of 3 standard errors. All pairs of statistics
have the correlation 0 or 0.5. The curves show the chance that the proportion is more than x; 20,000 simulated studies.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

M, TRUE, EFFECT, Q, RUNS = 100, 80, 3.0, 0.05, 20000


def tail(x):
    """1 - Phi(x) by the formula 26.2.17 of Abramowitz and Stegun, with an error of at most 7.5e-8."""
    t = 1 / (1 + 0.2316419 * np.abs(x))
    s = t * (0.319381530 + t * (-0.356563782 + t * (1.781477937 + t * (-1.821255978 + t * 1.330274429))))
    s = s * np.exp(-x * x / 2) / math.sqrt(2 * math.pi)
    return np.where(x >= 0, s, 1 - s)


def proportions(rho):
    rng = np.random.default_rng(9)
    out = []
    for _ in range(RUNS // 2000):
        x = math.sqrt(rho) * rng.standard_normal((2000, 1)) + math.sqrt(1 - rho) * rng.standard_normal((2000, M))
        x[:, TRUE:] += EFFECT
        p = tail(x)
        ok = np.sort(p, axis=1) <= Q * np.arange(1, M + 1) / M
        r = np.where(ok.any(axis=1), M - np.argmax(ok[:, ::-1], axis=1), 0)
        v = (p[:, :TRUE] <= Q * r[:, None] / M).sum(axis=1)
        out.append(v / np.maximum(r, 1))
    return np.concatenate(out)


GRID = np.linspace(0, 0.4, 161)
A, B = proportions(0.0), proportions(0.5)
assert abs(A.mean() - 0.040) < 5e-4 and abs(B.mean() - 0.035) < 5e-4
assert abs((A > 0).mean() - 0.454) < 5e-4 and abs((B > 0).mean() - 0.206) < 5e-4
assert abs((A > 0.2).mean() - 0.005) < 5e-4 and abs((B > 0.2).mean() - 0.053) < 5e-4
CURVES = [[(float(g), float((s > g).mean())) for g in GRID] for s in (A, B)]

ALT = ("Two falling curves for x from 0 to 0.4. The curve for the correlation 0 starts at 0.454, falls fast after 0.05 and is close to 0 "
       "after 0.2. The curve for the correlation 0.5 starts at 0.206, crosses the other one near 0.12 and is still above 0.02 at 0.4.")


@figure("p7-mltp-dependence", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def dependence(c):
    c.axes(0, 0.4, 0, 0.5, xlabel="x", ylabel="", xticks=[0.1, 0.2, 0.3, 0.4], yticks=[0.1, 0.2, 0.3, 0.4, 0.5], over=0.0)
    c.curve(CURVES[0], color="ink", width=0.9)
    c.curve(CURVES[1])
    c.label((0.09, 0.3), "\\rho = 0", pos="right", size="footnotesize")
    c.label((0.23, 0.06), "\\rho = 0.5", pos="above right", color="accent", size="footnotesize")
