"""P6, Chapter 2, fig:itoi-wong-zakai. Polygons of a Brownian path and the solutions of dx = x dB^n.

A path of 1024 steps on [0, 1] from numpy's default generator with the seed 15. (a) The path and its polygons B^n at
4 and 16 equal steps. (b) The solutions e^{B^n_t} of the ordinary equation from 1, the Stratonovich solution e^{B_t},
and the Itô solution e^{B_t - t/2} (dashed). The program solves the ordinary equation on each linear piece by Euler
steps and checks that it gives e^{B^n}.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _itoi import thin, walk

N = 1024
B = walk(np.random.default_rng(15), N, 1 / N)
T = np.linspace(0, 1, N + 1)
POLY = {m: np.interp(T, T[:: N // m], B[:: N // m]) for m in (4, 16)}

for m, p in POLY.items():
    x, fine = 1.0, 200
    for i in range(m):
        slope = (p[(i + 1) * N // m] - p[i * N // m]) * m
        for _ in range(fine):
            x += x * slope / (m * fine)
    assert abs(x - math.exp(p[-1])) < 0.02 * math.exp(p[-1])
    assert abs(p[-1] - B[-1]) < 1e-12
assert -1.4 < B.min() and B.max() < 1.4
ITO = np.exp(B - T / 2)
assert abs(ITO[-1] - math.exp(B[-1]) * math.exp(-0.5)) < 1e-12 and np.exp(B).max() < 4

ALT = ("Two panels. The first one shows a ragged Brownian path with two polygons through it, a coarse one with 4 pieces "
       "and a finer one with 16 pieces. The second one shows the exponentials of the two polygons, which follow the "
       "exponential of the path more and more closely, and a dashed curve, the Itô solution, which lies below them "
       "and moves away as time goes on.")


@figure("p6-itoi-wong-zakai", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def wong_zakai(a, b):
    a.axes(0, 1, -1.4, 1.4, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[-1, 0, 1], over=0.08, origin=(0, -1.4),
           zero="")
    a.path([(0, 0), (1, 0)], color="muted", width=0.3)
    a.curve(thin(T, B, 320), color="muted", width=0.5)
    for m, color in ((4, "series1"), (16, "series2")):
        a.path([(round(float(T[i]), 5), round(float(B[i]), 4)) for i in range(0, N + 1, N // m)], color=color,
               width=0.9)
    top = 4.0
    b.axes(0, 1, 0, top, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[1, 2, 3], over=0.12, origin=(0, 0), zero="")
    b.curve(thin(T, np.exp(B), 320), color="muted", width=0.6)
    for m, color in ((4, "series1"), (16, "series2")):
        b.curve([(round(float(t), 5), round(float(y), 4)) for t, y in zip(T[::4], np.exp(POLY[m])[::4])], color=color,
                width=0.9)
    b.curve(thin(T, ITO, 320), color="ink", width=0.8, dash="dashed")
