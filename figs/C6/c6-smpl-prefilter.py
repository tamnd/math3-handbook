"""C6, Chapter 2, fig:smpl-prefilter. A function sampled with and without the ideal filter, and the two errors.

f(t) = e(t) cos(0.6 pi t) + e(t) cos(3.2 pi t)/2 with e(t) = e^{-pi t^2/9}, sampled at the rate F = 2. The filter keeps
|xi| <= 1, so it keeps the first part and removes the second, up to 0.0001. The program computes the sampling series
of f and of the first part, and checks that the squared L^2 error without the filter is twice the best one.
"""

import numpy as np

from mhb.figlib import FULL, figure

F = 2.0


def low(t):
    return np.exp(-np.pi * t * t / 9) * np.cos(0.6 * np.pi * t)


def high(t):
    return 0.5 * np.exp(-np.pi * t * t / 9) * np.cos(3.2 * np.pi * t)


n = np.arange(-60, 61)


def series(f, t):
    return np.sinc(F * t[:, None] - n[None, :]) @ f(n / F)


T = np.linspace(-10, 10, 8001)
best = high(T)
plain = low(T) + high(T) - series(lambda s: low(s) + high(s), T)
assert np.max(np.abs(series(low, T) - low(T))) < 1e-4
e0, e1 = np.sum(best ** 2), np.sum(plain ** 2)
assert abs(e1 / e0 - 2) < 1e-3, e1 / e0

ALT = ("Two panels for times from -2.5 to 2.5. Left: a thin line for f, a slow wave with a fast ripple, the smooth "
       "function that the ideal filter keeps, and the function made from the samples of f, which passes through the "
       "marked samples but has a different shape. Right: the two errors. Without the filter the error is larger.")

S = np.linspace(-2.5, 2.5, 401)


def pts(y):
    return list(zip(S.tolist(), y.tolist()))


@figure("c6-smpl-prefilter", size=(FULL * 0.95, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def prefilter(left, right):
    f = low(S) + high(S)
    g = series(lambda s: low(s) + high(s), S)
    for c, cap in ((left, "$f$ and its two approximations"), (right, "the two errors")):
        c.axes(-2.5, 2.5, -1.1, 1.6, xlabel="t", ylabel="", xticks=[-2, -1, 0, 1, 2], yticks=[-1, 0, 1], over=0.12,
               zero="", origin=(-2.5, -1.1))
        c.construction((-2.5, 0), (2.5, 0))
        c.caption = cap
    left.polyline(pts(f), color="muted", width=0.6)
    left.polyline(pts(low(S)), color="series1", width=1.1)
    left.polyline(pts(g), color="series2", width=1.0, dash="dashed")
    for k in range(-5, 6):
        t = np.array([k / F])
        left.point((k / F, float((low(t) + high(t))[0])), r=1.4)
    right.polyline(pts(high(S)), color="series1", width=1.1)
    right.polyline(pts(f - g), color="series2", width=1.0, dash="dashed")
