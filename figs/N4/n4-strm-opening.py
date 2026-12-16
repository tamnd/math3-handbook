"""N4, Chapter 8, fig:strm-opening. The first four modes of a string on [0, 1] with fixed ends and the density
w(t) = 1/(1+t)^2: the eigenfunctions of -y'' = lambda w y with y(0) = y(1) = 0.

The modes are y_k(t) = sqrt(1+t) sin(k pi ln(1+t) / ln 2) with lambda_k = 1/4 + (k pi / ln 2)^2. The program checks the
equation by second differences, the end values, the k - 1 zeros at 2^(j/k) - 1, and the orthogonality with the weight w.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure, style

L2 = math.log(2.0)


def mode(k, t):
    return np.sqrt(1 + t) * np.sin(k * math.pi * np.log(1 + t) / L2)


def lam(k):
    return 0.25 + (k * math.pi / L2) ** 2


TS = np.linspace(0.0, 1.0, 801)
for k in range(1, 5):
    for t in TS[5:-5:37]:
        e = 1e-4
        d2 = (mode(k, t + e) - 2 * mode(k, t) + mode(k, t - e)) / e ** 2
        assert abs(-d2 - lam(k) * mode(k, t) / (1 + t) ** 2) < 1e-3 * lam(k)
    assert abs(mode(k, 0.0)) < 1e-12 and abs(mode(k, 1.0)) < 1e-12
    v = mode(k, TS[1:-1])
    assert int(np.sum(v[1:] * v[:-1] < 0)) == k - 1
    zs = [2 ** (j / k) - 1 for j in range(1, k)]
    assert all(abs(mode(k, z)) < 1e-12 for z in zs)
S = np.linspace(0.0, 1.0, 40001)
for j in range(1, 5):
    for k in range(1, j):
        assert abs(float(np.trapezoid(mode(j, S) * mode(k, S) / (1 + S) ** 2, S))) < 1e-8
MAX = [float(np.max(np.abs(mode(k, TS)))) for k in range(1, 5)]

ALT = ("Four curves on the interval from 0 to 1, all zero at both ends, scaled to height 1: one hump, two, three and "
       "four humps. The humps are narrower on the left, where the string is heavier, and wider on the right, so the "
       "zeros inside the interval lie left of the points where a uniform string has its zeros.")
H_IN = 2.0
COL = ["series1", "series2", "series3", "series4"]
DASH = ["solid", "dashed", "dotted", "dash dot"]


@figure("n4-strm-opening", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def opening(c):
    c.view(-0.08, 1.12, -1.35, 1.4)
    c.axes(0, 1.06, -1.2, 1.25, xlabel="t", ylabel="y", xticks=[0.5, 1], yticks=[-1, 1], over=0.06)
    for k in range(1, 5):
        c.path([(float(t), float(mode(k, t)) / MAX[k - 1]) for t in TS], color=COL[k - 1],
               width=style.CURVE if k == 1 else style.VECTOR, dash=DASH[k - 1])
        for j in range(1, k):
            c.point((2 ** (j / k) - 1, 0.0), color=COL[k - 1])
