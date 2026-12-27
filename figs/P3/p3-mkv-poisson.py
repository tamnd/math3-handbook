"""P3, Chapter 12, fig:mkv-poisson. Poisson processes of rate 1 from exponential gaps.

numpy seed 3 draws three paths N_t on [0, 20] from exponential gaps of mean 1 for panel (a), with the line t.
For panel (b) it draws 10000 paths on [0, 10] and the histogram of N_10, against the Poisson law of mean 10.
The program checks that each frequency is within 0.01 of the Poisson probability.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(3)


def arrivals(T):
    t = np.cumsum(rng.exponential(1.0, int(3 * T + 40)))
    assert t[-1] > T
    return t[t <= T]


PATHS = [arrivals(20) for _ in range(3)]
COUNTS = np.array([len(arrivals(10)) for _ in range(10000)])
K = np.arange(0, 23)
FREQ = np.array([(COUNTS == k).mean() for k in K])
PMF = np.array([math.exp(-10) * 10.0 ** k / math.factorial(k) for k in K])
assert PMF.min() > 0 and np.abs(FREQ - PMF).max() < 0.01

ALT = ("Two panels. (a) Three staircases that rise by one at random times, close to the diagonal line t up to "
       "t = 20. (b) A histogram of the number of arrivals by time 10, a hump centred at 10, with dots at the "
       "Poisson probabilities on top of the bars.")

SER = ["series1", "series2", "series3"]


def stairs(t, T):
    pts, n = [(0.0, 0.0)], 0
    for s in t:
        pts += [(float(s), n), (float(s), n + 1)]
        n += 1
    pts.append((T, n))
    return pts


@figure("p3-mkv-poisson", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def poisson(a, b):
    a.axes(0, 20, 0, 25, xlabel="t", ylabel="N_t", xticks=[5, 10, 15, 20], yticks=[5, 10, 15, 20, 25], over=0.8)
    a.segment((0, 0), (20, 20), color="muted", width=0.6, dash="dashed")
    for i, t in enumerate(PATHS):
        a.curve(stairs(t, 20.0), color=SER[i], width=0.7)
    a.caption = r"three paths and the line $t$"
    b.axes(0, 23, 0, 0.14, xlabel="k", ylabel="", xticks=[5, 10, 15, 20], yticks=[0.05, 0.1], over=0.01)
    for k, f in zip(K, FREQ):
        b.region([(k - 0.4, 0), (k + 0.4, 0), (k + 0.4, float(f)), (k - 0.4, float(f))], color="series1",
                 edge="series1", width=0.3)
    for k, p in zip(K, PMF):
        b.point((float(k), float(p)), color="series2", r=1.3)
    b.caption = r"$N_{10}$ in $10\,000$ runs"
