"""T3, Chapter 7, fig:anxf-error. The largest error |psi(y) - y| for 10 <= y <= x, and two bounds, on logarithmic axes.

The program checks |psi(10^6) - 10^6| = 413.4 and the place where the two bounds cross."""

from math import log, log10, sqrt

import numpy as np

from _anxf import mangoldt
from mhb.figlib import FULL, figure

N = 10 ** 6
PSI = np.cumsum(mangoldt(N))
n = np.arange(N + 1)
assert abs(PSI[N] - N + 413.403) < 1e-3
err = np.maximum(np.abs(PSI - n), np.r_[0, np.abs(PSI[:-1] - n[1:])])     # both sides of each jump
best = np.maximum.accumulate(err[10:])
LINE, last = [], None
for k, v in enumerate(best):
    if v != last:
        if last:
            LINE.append((log10(k + 10), log10(last)))
        LINE.append((log10(k + 10), log10(v)))
        last = v
LINE.append((6, log10(last)))
keep = [LINE[0]]                                    # leave out steps that are too small to see
for p in LINE[1:]:
    if p[0] - keep[-1][0] > 0.004 or p[1] - keep[-1][1] > 0.02:
        keep.append((p[0], keep[-1][1]))
        keep.append(p)
f = lambda u: (u * log(10) - sqrt(u * log(10))) / log(10)               # noqa: E731
h = lambda u: u / 2 + 2 * log10(u * log(10))                            # noqa: E731
U = [1 + k / 20 for k in range(221)]
cross = [u for u, w in zip(U, U[1:]) if h(u) > f(u) and h(w) <= f(w)]
assert abs(best[0] - 2.168) < 1e-3 and abs(last - 512.11) < 0.01
assert len(cross) == 1 and cross[0] < 9.3706 < cross[0] + 0.051
ALT = ("Logarithmic axes, x from 10 to a trillion. A staircase, the true largest error up to a million, rises from about 2 to about 500. "
       "From x = 20 on a dashed and a dotted curve lie above it. The dotted one is higher at first, and they cross near x = ten to the 9.4.")


@figure("t3-anxf-error", size=(FULL * 0.85, 2.9), aspect="auto", alt=ALT)
def error(c):
    c.axes(1, 12, 0, 10, xlabel="x", ylabel="", xticks=[2, 4, 6, 8, 10, 12], xticklabels=[f"10^{{{k}}}" for k in (2, 4, 6, 8, 10, 12)],
           yticks=[2, 4, 6, 8, 10], yticklabels=[f"10^{{{k}}}" for k in (2, 4, 6, 8, 10)], origin=(1, 0), over=0.3, zero="")
    c.curve([(u, f(u)) for u in U], color="series2", dash="dashed", width=1.1)
    c.curve([(u, h(u)) for u in U], color="series3", dash="dotted", width=1.1)
    c.curve(keep, color="series1", width=1.0)
