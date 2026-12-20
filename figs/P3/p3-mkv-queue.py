"""P3, Chapter 12, fig:mkv-queue. The M/M/1 queue with arrival rate 2 and service rate 3.

numpy seed 9. Panel (a) draws the number in the system against time up to t = 100, from an empty queue. Panel (b)
draws the fractions of time with k in the system for k = 0, ..., 8 over a run up to t = 100000, against the
geometric law (1/3)(2/3)^k. The program checks that each fraction is within 0.01 of its probability.
"""

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(9)
LAM, MU = 2.0, 3.0


def run(T):
    t, n, times, sizes = 0.0, 0, [0.0], [0]
    occ = np.zeros(60)
    while True:
        rate = LAM + (MU if n > 0 else 0.0)
        dt = rng.exponential(1 / rate)
        if t + dt > T:
            occ[min(n, 59)] += T - t
            break
        occ[min(n, 59)] += dt
        t += dt
        n += 1 if rng.random() < LAM / rate else -1
        times.append(t)
        sizes.append(n)
    return times, sizes, occ / T


TIMES, SIZES, _ = run(100.0)
_, _, FRAC = run(100000.0)
K = np.arange(9)
GEO = (1 / 3) * (2 / 3) ** K
assert np.abs(FRAC[:9] - GEO).max() < 0.01

ALT = ("Two panels. (a) A step path of the queue length against time up to 100; it returns to 0 often and "
       "climbs to about ten at its highest. (b) Bars for the fraction of time with k customers, decreasing in k "
       "from about one third, with dots for the geometric law on top of the bars.")

HI = max(SIZES) + 1


@figure("p3-mkv-queue", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def queue(a, b):
    a.axes(0, 100, 0, HI, xlabel="t", ylabel="Q_t", xticks=[25, 50, 75, 100], yticks=None, over=3)
    pts = []
    for k, s in enumerate(TIMES):
        e = TIMES[k + 1] if k + 1 < len(TIMES) else 100.0
        pts += [(s, SIZES[k]), (e, SIZES[k])]
    a.curve(pts, color="series1", width=0.5)
    a.caption = r"the number in the system"
    b.axes(-0.6, 8.6, 0, 0.4, xlabel="k", ylabel="", xticks=[0, 2, 4, 6, 8], yticks=[0.1, 0.2, 0.3], over=0.02,
           origin=(-0.6, 0), zero="")
    for k in K:
        b.region([(k - 0.35, 0), (k + 0.35, 0), (k + 0.35, float(FRAC[k])), (k - 0.35, float(FRAC[k]))],
                 color="series1", edge="series1", width=0.3)
        b.point((float(k), float(GEO[k])), color="series2", r=1.4)
    b.caption = r"time fractions against $\frac13 (\frac23)^k$"
