"""N13, Chapter 5, fig:hlp-khinchin. The distribution of a sum of 12 terms with random signs.

The coefficients have the sum of squares 1. The program takes all 2^12 signs, finds the measure of the set where the
absolute value is above alpha, checks it against the bound 2 exp(-alpha^2 / 2), and checks the fourth moments
3 - 2 sum a_j^4, which are 2.8333 for equal coefficients and 2.1163 for coefficients that are proportional to 1/j.
"""

import numpy as np

from mhb.figlib import FULL, figure

N = 12
SIGNS = 1 - 2 * ((np.arange(2 ** N)[:, None] >> np.arange(N)) & 1)


def values(a):
    a = np.asarray(a, float)
    a = a / np.sqrt(np.sum(a * a))
    return np.abs(SIGNS @ a), a


def measure(v, alpha):
    return float(np.mean(v > alpha + 1e-6))


EQUAL, A = values(np.ones(N))
DECAY, B = values(1 / np.arange(1, N + 1))
for v, a, m in ((EQUAL, A, 2.8333), (DECAY, B, 2.1163)):
    assert abs(np.mean(v ** 4) - (3 - 2 * np.sum(a ** 4))) < 1e-9 and abs(np.mean(v ** 4) - m) < 5e-5
    assert all(measure(v, t) <= 2 * np.exp(-t * t / 2) for t in np.linspace(0, 4, 401))
assert abs(measure(EQUAL, 0) - 0.7744) < 5e-5 and measure(EQUAL, 0.58) == measure(EQUAL, 1.15) < 0.39
START = float(np.sqrt(2 * np.log(2)))

ALT = ("Two panels with alpha from 0 to 4 and the measure from 0 to 1. Left: a step curve that falls from about 0.77 to "
       "0 in six large steps. Right: a curve with many small steps that falls from 1 to 0 near alpha = 2.5. In both "
       "panels a dashed curve that falls from 1 at alpha = 1.18 lies above the steps.")


@figure("n13-hlp-khinchin", size=(FULL * 0.95, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def khinchin(left, right):
    for c, v, m, cap in ((left, EQUAL, 400, r"$a_j = 12^{-1/2}$"), (right, DECAY, 160, r"$a_j = c/j$")):
        c.axes(0, 4, 0, 1, xlabel=r"\alpha", ylabel="", xticks=[0, 1, 2, 3, 4], yticks=[0.5, 1], zero="", over=0.06)
        c.path([(t, 2 * np.exp(-t * t / 2)) for t in np.linspace(START, 4, 120)], color="muted", width=0.9, dash="dashed")
        cuts = sorted(set(np.round(v, 9))) if len(set(np.round(v, 9))) < 20 else list(np.linspace(0, 4, m))
        pts, last = [], 0.0
        for t in cuts:
            y = measure(v, last)
            pts += [(last, y), (float(t), y)]
            last = float(t)
        pts += [(last, measure(v, last + 1e-6)), (4, 0)]
        c.path(pts, color="accent", width=1.2)
        c.caption = cap
