"""P4, Chapter 12, fig:ctm-passage. The density of T_1, and its tail on logarithmic scales.

The dots come from 20000 paths with 400 steps of the length 0.1 and the bridge step, seed 4. The program checks them
against P(T_1 > t) = P(|B_t| < 1) within four standard errors, the median 2.198 and P(T_1 > 100) = 0.0797.
"""

import math

import numpy as np
from _ctm import bridge_max, phi, tail

from mhb.figlib import FULL, figure

RUNS, H, N = 20000, 0.1, 400


def surv(t):
    return 1 - tail(1 / math.sqrt(t))


rng = np.random.default_rng(4)
x, top = np.zeros(RUNS), np.full(RUNS, -np.inf)
DOTS = []
for k in range(1, N + 1):
    y = x + math.sqrt(H) * rng.standard_normal(RUNS)
    top, x = np.maximum(top, bridge_max(rng, x, y, H)), y
    if k in (5, 10, 20, 40, 80, 160, 400):
        t, p = k * H, float((top < 1).mean())
        assert abs(p - surv(t)) < 4 * math.sqrt(surv(t) * (1 - surv(t)) / RUNS)
        DOTS.append((math.log10(t), math.log10(p)))
MED = 2.198
assert abs(tail(1 / math.sqrt(MED)) - 0.5) < 1e-4 and abs(surv(100) - 0.0797) < 5e-5


def density(t):
    return phi(1 / math.sqrt(t)) / t ** 1.5


ALT = ("Two panels. In panel a a curve rises steeply from 0 to a peak near the time one third and falls slowly. A "
       "dashed vertical line is at 2.198. In panel b, with logarithmic scales, a curve starts near 1 and falls to a "
       "straight dashed line, which it follows from the time 10 on. Seven dots lie on the curve.")


@figure("p4-ctm-passage", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def passage(a, b):
    a.axes(0, 6, 0, 0.35, xlabel="t", ylabel="", xticks=[1, 3, 4, 5], yticks=[0.2, 0.4], over=0.2)
    a.curve([(0, 0)] + [(k / 40, density(k / 40)) for k in range(1, 81)] +
            [(2 + k / 10, density(2 + k / 10)) for k in range(1, 41)],
            color="series1", width=1.0)
    a.path([(MED, 0), (MED, 0.4)], color="ink", width=0.7, dash="dashed")
    a.label((MED, 0), "2.198", pos="below", size="footnotesize")
    b.axes(-1, 2, -1.3, 0, xlabel="t", ylabel=r"\mathbb{P}(T_1 > t)", xticks=[-1, 0, 1, 2],
           xticklabels=["0.1", "1", "10", "100"], yticks=[-1, 0], yticklabels=["0.1", "1"], origin=(-1, -1.3),
           over=0.08, zero="")
    logs = [-1 + k / 30 for k in range(91)]
    b.path([(u, math.log10(math.sqrt(2 / math.pi)) - u / 2) for u in (-0.2, 2)], color="ink", width=0.7, dash="dashed")
    b.curve([(u, math.log10(surv(10 ** u))) for u in logs], color="series1", width=1.0)
    for p in DOTS:
        b.point(p, color="series2", r=1.7)
