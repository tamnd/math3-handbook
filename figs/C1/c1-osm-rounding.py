"""C1, Chapter 10, fig:osm-rounding. The error at t = 1 of the classical Runge-Kutta method for y' = y cos t, y(0) = 1,
with n = 10^(k/2) steps, k = 2, ..., 12, so h from 0.1 to 10^-6, in double precision (unit roundoff 1.1e-16) and in
single precision (6.0e-8; numpy float32, with the step h rounded to single precision). The program checks that the
double precision error falls with slope 4 to below 2e-14 at h = 10^-3 and then stays below 1e-13; and that the single
precision error has its smallest value, below 1e-7, at h between 10^-2.5 and 10^-1.5, and is more than 1,000 times
larger at h = 10^-6."""

import math

import numpy as np

from _c1 import logaxes
from _osm import rk4
from mhb.figlib import WIDE, figure

EXACT = math.exp(math.sin(1))
KS = list(range(2, 13))
F32 = np.float32


def run(n, single):
    if single:
        f = lambda t, y: y * F32(math.cos(t))
        h, y = F32(1 / n), F32(1.0)
    else:
        f = lambda t, y: y * math.cos(t)
        h, y = 1 / n, 1.0
    for i in range(n):
        y = rk4(f, i / n, y, h)
    return abs(float(y) - EXACT)


ERR = {s: [run(round(10 ** (k / 2)), s) for k in KS] for s in (False, True)}
D, S = ERR[False], ERR[True]
assert D[4] < 2e-14 and max(D[4:]) < 1e-13 and abs(math.log10(D[0] / D[2]) / 1 - 4) < 0.1, D
j = int(np.argmin(S))
assert S[j] < 1e-7 and 1.5 <= KS[j] / 2 <= 2.5 and S[-1] > 1000 * S[j], S

ALT = ("A plot of the error against the step h from 10^-6 to 10^-1, both on scales of powers of ten, the error from "
       "10^-16 to 10^-2. In double precision the error falls along a line of slope 4 from 10^-6 at h = 0.1 to 10^-14 "
       "at h = 10^-3, and then stays flat near 2 x 10^-14 as h shrinks further. In single precision the error falls "
       "to 5 x 10^-8 at h = 10^-2 and then rises again as h shrinks, to between 4 x 10^-4 and 2 x 10^-3 at the "
       "smallest steps: rounding has taken over.")


@figure("c1-osm-rounding", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def plot(c):
    logaxes(c, -6, -1, -16, -2, xlabel="h", ylabel="\\text{error}", xticks=[-6, -5, -4, -3, -2, -1],
            yticks=[-16, -12, -8, -4], over=0.1)
    for i, (single, lab) in enumerate(((False, "\\text{double}"), (True, "\\text{single}"))):
        col = f"series{i + 1}"
        pts = [(-k / 2, math.log10(e)) for k, e in zip(KS, ERR[single])]
        c.polyline(pts, color=col, width=1.0, dash="solid" if i == 0 else "dashed")
        for p in pts:
            c.point(p, r=1.1, color=col)
        c.label(pts[7], lab, pos="above right", size="footnotesize", color=col, gap=5)
