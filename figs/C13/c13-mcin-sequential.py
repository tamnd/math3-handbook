"""C13, Chapter 1, fig:mcin-sequential. One run of the rule of Chow and Robbins on the quarter disc, with z = 1.96,
eps = 0.05 and n_0 = 2, from numpy's generator with the seed 13. The curve is the half width
z sqrt(s_n^2 + 1/n)/sqrt(n) for n from 2 to the stop N, on log scales; the dashed line is eps; the faint curve is
z sigma/sqrt(n) with sigma^2 = p(1 - p), p = 0.785398. Checked: C = z^2 sigma^2/eps^2 = 259.0; the run stops at
N = 244, the value in the caption; at N the half width is at most eps and at N - 1 it is above eps."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402

ZQ, EPS = 1.96, 0.05
P = math.atan(1.0)
SIG = math.sqrt(P * (1 - P))
C = ZQ * ZQ * SIG * SIG / EPS ** 2
assert abs(C - 259.0) < 0.05

U = np.random.default_rng(13).random((5000, 2))
Y = ((U ** 2).sum(axis=1) <= 1).astype(float)
NN = np.arange(1, len(Y) + 1)
MEAN = np.cumsum(Y) / NN
S2 = np.where(NN > 1, (np.cumsum(Y * Y) - NN * MEAN ** 2) / np.maximum(NN - 1, 1), 0.0)
HALF = ZQ * np.sqrt(np.maximum(S2, 0) + 1 / NN) / np.sqrt(NN)
STOP = next(n for n in range(2, len(Y) + 1) if HALF[n - 1] <= EPS)
assert STOP == 244
assert HALF[STOP - 1] <= EPS < HALF[STOP - 2]

ALT = (f"A log-log plot of the estimated half width against n from 2 to 1000. The curve starts near 1 and falls, "
       f"with small wiggles, until it meets the dashed line at 0.05 at n = {STOP}, where a dot marks the stop. A "
       f"faint smooth curve of slope minus one half lies close to it.")


@figure("c13-mcin-sequential", size=(FULL, 2.9), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 3, -2, 0.3, xlabel="n", ylabel=r"\text{half width}", xticks=range(4),
           xticklabels=[f"10^{{{j}}}" for j in range(4)], yticks=[-2, -1, 0],
           yticklabels=["10^{-2}", "10^{-1}", "1"], origin=(0, -2), over=0.12)
    xs = np.linspace(math.log10(2), 3, 60)
    c.curve(np.c_[xs, np.log10(ZQ * SIG) - xs / 2], color="light", width=style.VECTOR)
    c.segment((0, math.log10(EPS)), (3, math.log10(EPS)), color="muted", width=style.CTRL, dash="dashed")
    pts = [(math.log10(n), math.log10(HALF[n - 1])) for n in range(2, STOP + 1)]
    c.curve(pts, color="series1")
    c.point(pts[-1], label=f"N = {STOP}", pos="below right", color="ink", r=1.9, size="footnotesize")
    c.label((3, math.log10(EPS)), r"\varepsilon", pos="above left", size="footnotesize")
