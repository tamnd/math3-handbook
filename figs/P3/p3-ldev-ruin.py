"""P3, Chapter 8, fig:ldev-ruin. The Cramer-Lundberg model with claims Exp(1), lambda = 1 and c = 1.2.

Panel (a) draws ten paths of the capital U(t) = u + ct - (the claims up to t) from u = 5 for t in [0, 40] (numpy
seed 11); a path that reaches a negative capital is drawn in the second colour and stops there. Panel (b) simulates
20 000 walks with the steps Z_j = Y_j - c T_j for 2000 steps (numpy seed 12) and takes their maxima M over j >= 1, so
that psi(u) = P(M > u) for every u at once. It draws log10 of the simulated psi(u) for u = 0, 1, ..., 25 (dots), the
exact value (lambda/c) e^{-Ru} (solid) and Lundberg's bound e^{-Ru} (dashed), with R = 1/6, and checks that the
simulated values are within 4 standard errors of the exact ones.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

LAM, C, U0, T = 1.0, 1.2, 5.0, 40.0
R = 1 - LAM / C
assert abs(R - 1 / 6) < 1e-12


def path(rng):
    pts, t, u = [(0.0, U0)], 0.0, U0
    while True:
        gap = rng.exponential(1 / LAM)
        if t + gap > T:
            pts.append((T, u + C * (T - t)))
            return pts, False
        t, u = t + gap, u + C * gap
        pts.append((t, u))
        u -= rng.exponential(1.0)
        pts.append((t, u))
        if u < 0:
            return pts, True


rng = np.random.default_rng(11)
PATHS = [path(rng) for _ in range(10)]
RUINED = sum(r for _, r in PATHS)
assert 1 <= RUINED <= 7

rng = np.random.default_rng(12)
WALKS, STEPS = 20_000, 2000
MAXIMA = np.concatenate([np.cumsum(rng.exponential(1.0, (2000, STEPS)) - C * rng.exponential(1 / LAM, (2000, STEPS)),
                                   axis=1).max(axis=1) for _ in range(WALKS // 2000)])
US = list(range(26))
SIM = [float((MAXIMA > u).mean()) for u in US]


def exact(u):
    return LAM / C * math.exp(-R * u)


assert all(abs(s - exact(u)) < 4 * math.sqrt(exact(u) * (1 - exact(u)) / WALKS) for u, s in zip(US, SIM))

ALT = ("Two panels. (a) Ten saw-tooth paths start at 5, rise with the slope 1.2 and drop at the claims; some reach a "
       "negative value and stop, the others end between about 12 and 20 at t = 40. (b) On a log scale, dots fall on "
       "a straight solid line from about 0.83 at u = 0 to about 0.013 at u = 25, and a dashed parallel line lies "
       "above them.")


@figure("p3-ldev-ruin", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def ruin(a, b):
    top = max(max(y for _, y in p) for p, _ in PATHS)
    low = min(min(y for _, y in p) for p, _ in PATHS)
    a.axes(0, 44, low - 0.5, top + 1, xlabel="t", ylabel="U(t)", xticks=[10, 20, 30, 40], yticks=[0, 5, 10, 15, 20],
           origin=(0, 0), over=0.0)
    for p, ruined in PATHS:
        a.polyline(p, color="series2" if ruined else "series1", width=0.8 if ruined else 0.5)
        if ruined:
            a.point(p[-1], color="series2", r=1.3)
    a.caption = r"ten paths from $u = 5$"
    b.axes(0, 26, -2.2, 0.2, xlabel="u", ylabel="", xticks=[5, 10, 15, 20, 25], yticks=[-2, -1, 0],
           yticklabels=["0.01", "0.1", "1"], origin=(0, -2.2), over=0.0)
    b.function(lambda u: math.log10(exact(u)), 0, 25, n=2, color="series1", width=0.9)
    b.function(lambda u: -R * u / math.log(10), 0, 25, n=2, color="series2", width=0.9, dash="dashed")
    for u, s in zip(US, SIM):
        b.point((u, math.log10(s)), color="series1", r=1.2)
    b.label((6, -6 * R / math.log(10)), r"e^{-Ru}", pos="above right", size="footnotesize", color="series2")
    b.label((14, math.log10(exact(14))), r"\psi(u)", pos="below left", size="footnotesize", color="series1")
    b.caption = r"the ruin probability $\psi(u)$"
