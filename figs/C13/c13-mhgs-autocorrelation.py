"""C13, Chapter 7, fig:mhgs-autocorrelation. Sample autocorrelations at the lags 0 to 20 of three chains, each with
10^5 steps after a start at a point of the target, with numpy's generator and the seed 76: the x-marginal of the
systematic scan Gibbs sampler for the bivariate normal law with rho = 0.9; the exact slice sampler X' = W (X + E) for
the exponential law; the slice sampler with stepping out (w = 1, m = 10) and shrinkage for the same law. The lines
are the exact autocorrelations 0.81^k and 2^-k of the first two chains. Checked: at the lags 1 to 5, the sample
autocorrelations of the first two chains are within 0.03 of the exact values; the stepping out chain has a larger
autocorrelation than the exact slice sampler at the lags 1, 2 and 3."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import WIDE, figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402

N, LAGS = 100000, 20
RNG = np.random.default_rng(76)


def acf(x, m):
    x = x - x.mean()
    v = np.dot(x, x) / len(x)
    return np.array([np.dot(x[: len(x) - k], x[k:]) / len(x) / v for k in range(m + 1)])


def gibbs(rho):
    s = math.sqrt(1 - rho * rho)
    z = RNG.standard_normal((N, 2))
    out = np.empty(N)
    x = RNG.standard_normal()
    for k in range(N):
        y = rho * x + s * z[k, 0]
        x = rho * y + s * z[k, 1]
        out[k] = x
    return out


def slice_exact():
    w, e = RNG.random(N), RNG.exponential(1.0, N)
    out = np.empty(N)
    x = RNG.exponential()
    for k in range(N):
        x = w[k] * (x + e[k])
        out[k] = x
    return out


def slice_stepping(width=1.0, m=10):
    out = np.empty(N)
    x = RNG.exponential()

    def f(t):
        return math.exp(-t) if t > 0 else 0.0

    for k in range(N):
        u = f(x) * RNG.random()
        lo = x - width * RNG.random()
        hi = lo + width
        j = int(m * RNG.random())
        kk = m - 1 - j
        while j > 0 and u < f(lo):
            lo -= width
            j -= 1
        while kk > 0 and u < f(hi):
            hi += width
            kk -= 1
        while True:
            x1 = lo + (hi - lo) * RNG.random()
            if u < f(x1):
                x = x1
                break
            if x1 < x:
                lo = x1
            else:
                hi = x1
        out[k] = x
    return out


A = [acf(gibbs(0.9), LAGS), acf(slice_exact(), LAGS), acf(slice_stepping(), LAGS)]
K = np.arange(LAGS + 1)
EXACT = [0.81 ** K, 0.5 ** K]
for a, e in zip(A[:2], EXACT):
    assert np.all(np.abs(a[1:6] - e[1:6]) < 0.03), (a[1:6], e[1:6])
assert np.all(A[2][1:4] > A[1][1:4])

ALT = ("Autocorrelation against the lag from 0 to 20, all starting at 1 at lag 0. Filled dots for the Gibbs chain lie "
       f"on a slowly falling curve, still about {A[0][10]:.2f} at lag 10. Hollow dots for the exact slice sampler lie "
       f"on a fast falling curve, about {A[1][3]:.2f} at lag 3 and near 0 from lag 7 on. Triangles for the slice "
       f"sampler with stepping out lie a little above the hollow dots, about {A[2][3]:.2f} at lag 3.")


def triangle(x, y, dx=0.22, dy=0.035):
    return [(x - dx, y - dy * 0.6), (x + dx, y - dy * 0.6), (x, y + dy)]


@figure("c13-mhgs-autocorrelation", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def draw(cv):
    cv.axes(0, LAGS, 0, 1, xlabel="k", ylabel="", xticks=[0, 5, 10, 15, 20], yticks=[0, 0.5, 1], origin=(0, 0),
            over=0.6)
    t = np.linspace(0, LAGS, 300)
    cv.curve(np.c_[t, 0.81 ** t], color="series1", width=style.CTRL)
    cv.curve(np.c_[t, 0.5 ** t], color="series2", width=style.CTRL, dash="dashed")
    for k in K:
        cv.point((k, A[0][k]), r=1.4, color="series1")
        cv.point((k, A[1][k]), r=1.4, color="series2", hollow=True)
        cv.polygon(triangle(k, A[2][k]), fill="series3", color="series3", width=0.3)
