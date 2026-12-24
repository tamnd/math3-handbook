"""P8, Chapter 10, fig:chn-gap. A process with a bounded supremum and an infinite entropy integral.

The points are t_k = e_k / sqrt(1 + log k). Panel (a) shows the first three in a projection. Panel (b) shows for the
first n points the entropy integral and the mean of the supremum of <g, t_k>. A best net takes the last point as
centre, so N(e) = 1 + #{k < n : a_k^2 + a_n^2 >= e^2}. The program checks the values of the chapter for n = 10, 1000
and 10^6.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

SIZES = [10, 100, 1000, 10**4, 10**5, 10**6]


def lengths(n):
    return 1 / np.sqrt(1 + np.log(np.arange(1, n + 1)))


def entropy(n):
    a = lengths(n)
    d = np.append(np.hypot(a[:-1], a[-1]), 0.0)
    return float(((d[:-1] - d[1:]) * np.sqrt(np.log(np.arange(2, n + 1)))).sum())


def upper(x):
    return 0.5 * math.erfc(x / math.sqrt(2))


def mean(n):
    total, step = 0.0, 0.02
    ks, ws, k = [], [], 1
    while k <= n:
        w = min(max(1, k // 500), n - k + 1)
        ks.append(k + (w - 1) / 2)
        ws.append(w)
        k += w
    for i in range(351):
        u = i * step
        p = [upper(u * math.sqrt(1 + math.log(k))) for k in ks]
        below = sum(w * math.log1p(-q) for w, q in zip(ws, p))
        negative = sum(w * math.log(max(q, 1e-300)) for w, q in zip(ws, p))
        total += (step if i else step / 2) * (-math.expm1(below) - math.exp(negative))
    return total


MEAN, INTEGRAL = [mean(n) for n in SIZES], [entropy(n) for n in SIZES]
assert np.allclose([MEAN[0], MEAN[2], MEAN[5]], [1.043, 1.376, 1.460], atol=6e-4)
assert np.allclose([INTEGRAL[0], INTEGRAL[2], INTEGRAL[5]], [1.547, 2.037, 2.360], atol=6e-4)
A = [float(x) for x in lengths(3)]

ALT = ("(a) Three axes in space with a dot on each. The dots are at the distances 1, 0.77 and 0.69 from the origin. "
       "(b) The upper dots rise from 1.5 to 2.4, and the lower dots rise from 1.0 to 1.5 and become flat.")
AXES = [(-0.62, -0.5), (1.0, -0.12), (0.0, 1.0)]


@figure("p8-chn-gap", size=(FULL, 1.95), panels=2, share=False, aspect="auto", alt=ALT)
def gap(a, b):
    a.view(-1.6, 1.8, -0.85, 1.4)
    for k, (x, y) in enumerate(AXES):
        a.arrow((0, 0), (1.25 * x, 1.25 * y), color="muted", width=0.7)
        a.segment((0, 0), (A[k] * x, A[k] * y), color="accent", width=1.4)
        a.point((A[k] * x, A[k] * y), f"t_{k + 1}", pos=["above left", "below", "right"][k], color="accent", r=2.0)
    a.caption = "three points"
    b.axes(0, 6.3, 0, 2.6, xlabel="n", ylabel="", xticks=[2, 4, 6], xticklabels=["10^2", "10^4", "10^6"],
           yticks=[1, 2], over=0.15)
    for ys, color in ((INTEGRAL, "accent"), (MEAN, "ink")):
        for n, y in zip(SIZES, ys):
            b.point((math.log10(n), y), color=color, r=1.7)
    b.label((3, INTEGRAL[2]), "entropy integral", pos="above left", math=False, size="footnotesize")
    b.label((4, 1.3), "mean of the supremum", pos="below", math=False, size="footnotesize")
    b.caption = "the first $n$ points"
