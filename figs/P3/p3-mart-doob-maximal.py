"""P3, Chapter 10, fig:mart-doob-maximal. Doob's maximal inequality for the submartingale |S_n|.

Panel (a): numpy seed 10 draws one fair walk of 100 steps; the panel draws |S_k| and its running maximum. Panel (b):
numpy seed 11 draws 20000 walks of 100 steps, and the dots are the fractions with max_{k <= 100} |S_k| >= l, on a
log scale, for l = 4, 6, ..., 34. The solid curve is Doob's bound E|S_100| / l, with E|S_100| = 7.9589, and the
dashed curve is Kolmogorov's bound 100 / l^2, which is Doob's inequality for S_n^2. The program checks that each
fraction lies below both bounds.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 100
EABS = sum(abs(N - 2 * j) * math.comb(N, j) for j in range(N + 1)) / 2 ** N
assert abs(EABS - 7.958924) < 1e-6
rng = np.random.default_rng(10)
S = np.abs(np.concatenate([[0], np.cumsum(rng.choice([-1, 1], size=N))]))
RUN = np.maximum.accumulate(S)
rng = np.random.default_rng(11)
MAX = np.abs(np.cumsum(rng.choice([-1, 1], size=(20000, N)), axis=1)).max(axis=1)
LEVELS = list(range(4, 35, 2))
TAIL = {lv: float((MAX >= lv).mean()) for lv in LEVELS}
for lv, t in TAIL.items():
    assert t <= min(1, EABS / lv) and t <= min(1, N / lv ** 2) + 0.01
TOP = int(RUN.max()) + 3

ALT = ("Two panels. (a) A jagged path of the absolute value of a walk, and a staircase above it for the running "
       "maximum. (b) On a log scale, dots for the tail of the maximum fall steeply; a solid curve for Doob's bound "
       "falls slowly, and a dashed curve for Kolmogorov's bound falls faster but stays above the dots.")


@figure("p3-mart-doob-maximal", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def doob(a, b):
    a.axes(0, 10, 0, TOP, xlabel="k", ylabel="", xticks=[2.5, 5, 7.5, 10], xticklabels=["25", "50", "75", "100"],
           yticks=[5, 10], over=0.4)
    a.curve([(k / 10, float(S[k])) for k in range(N + 1)], color="series1", width=0.7)
    a.curve([(k / 10, float(RUN[k])) for k in range(N + 1)], color="series2", width=0.9)
    a.label((10, float(S[N])), r"\lvert S_k \rvert", pos="right", size="footnotesize", color="series1")
    a.label((10, float(RUN[N])), r"\max_{j \le k} \lvert S_j \rvert", pos="above left", size="footnotesize",
            color="series2")
    a.caption = r"one path"
    lo = -3.3
    b.axes(0, 36, lo, 0, xlabel="l", ylabel="", xticks=[10, 20, 30], yticks=[-3, -2, -1, 0],
           yticklabels=["0.001", "0.01", "0.1", "1"], origin=(0, lo), over=1.0, zero="")
    b.curve([(x / 4, math.log10(min(1, EABS / (x / 4)))) for x in range(16, 145)], color="series2", width=0.9)
    b.curve([(x / 4, math.log10(min(1, N / (x / 4) ** 2))) for x in range(16, 145)], color="series3", width=0.9,
            dash="dashed")
    for lv, t in TAIL.items():
        if t > 0:
            b.point((lv, math.log10(t)), color="series1", r=1.5)
    b.label((30, math.log10(EABS / 30)), r"\text{Doob}", pos="above", size="footnotesize", color="series2")
    b.label((22, math.log10(N / 484)), r"\text{Kolmogorov}", pos="below left", size="footnotesize",
            color="series3")
    b.caption = r"$\mathbb{P}(\max_{k \le 100} \lvert S_k \rvert \ge l)$ and two bounds"
