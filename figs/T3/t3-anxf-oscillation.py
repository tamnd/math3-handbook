"""T3, Chapter 7, fig:anxf-oscillation. The quotient (psi(x) - x)/sqrt(x) for 10 <= x <= 10^6 on a logarithmic axis.

The program checks its largest value 0.7102 and its lower bound -0.9552. The line shows the smallest and the largest value in each
of 900 short parts of the axis."""

from math import log10

import numpy as np

from _anxf import mangoldt
from mhb.figlib import FULL, figure

N = 10 ** 6
PSI = np.cumsum(mangoldt(N))
n = np.arange(11, N + 1)
hi = (PSI[n] - n) / np.sqrt(n)                      # at n
lo = (PSI[n - 1] - n) / np.sqrt(n)                  # the limit from the left
assert abs(max(hi.max(), (PSI[10] - 10) / 10 ** 0.5) - 0.7102) < 5e-5 and abs(lo.min() + 0.9552) < 5e-5
W = 1 / abs(0.5 + 14.134725j)
assert abs(W - 0.0707) < 5e-5
M = 900
cell = np.minimum((np.log10(n) - 1) / 5 * M, M - 1).astype(int)
LINE = []
for k in range(M):
    at = np.flatnonzero(cell == k)
    if len(at) == 0:
        continue
    if len(at) <= 3:
        for i in at:
            LINE += [(log10(n[i]), lo[i]), (log10(n[i]), hi[i])]
        continue
    a, b = float(min(lo[at].min(), hi[at].min())), float(max(hi[at].max(), lo[at].max()))
    x = 1 + 5 * (k + 0.5) / M
    pair = [a, b] if LINE[-1][1] <= (a + b) / 2 else [b, a]
    LINE += [(x - 0.001, pair[0]), (x + 0.001, pair[1])]
ALT = ("A ragged line over x from 10 to one million on a logarithmic axis. It goes up and down between about minus 0.95 and 0.71 "
       "without a visible trend. Two dashed lines at plus and minus 0.0707 lie close to the axis, and the line crosses both many times.")


@figure("t3-anxf-oscillation", size=(FULL, 2.6), aspect="auto", alt=ALT)
def oscillation(c):
    c.axes(1, 6, -1, 0.8, xlabel="x", ylabel="", xticks=range(1, 7), xticklabels=["10"] + [f"10^{{{k}}}" for k in range(2, 7)],
           yticks=[-1, -0.5, 0, 0.5], origin=(1, -1), over=0.08, zero="")
    c.construction((1, 0), (6, 0))
    c.curve(LINE, color="series1", width=0.6)
    for y in (W, -W):
        c.segment((1, y), (6, y), color="series2", dash="dashed", width=1.0)
