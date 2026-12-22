"""C6, Chapter 3, fig:fftp-rounding. The relative error of the radix-2 transform in single precision.

One signal with normal real and imaginary parts for each length 2^4 to 2^16, from the seed 1. Each product and each sum
is rounded to single precision, as in round.go. The program checks that no error exceeds u log2 N."""

import math

import numpy as np

from _fftp import noise
from mhb.figlib import FULL, figure

U = 2.0 ** -24
f32 = np.float32


def single(re, im):
    """The transform of re + i im in single precision, by radix 2."""
    N = len(re)
    if N == 1:
        return re.copy(), im.copy()
    a, b = single(re[::2], im[::2])
    u, v = single(re[1::2], im[1::2])
    k = np.arange(N // 2)
    w = np.exp(-2j * np.pi * k / N)
    c, s = w.real.astype(f32), w.imag.astype(f32)
    p, q = c * u - s * v, c * v + s * u
    assert p.dtype == f32 and a.dtype == f32
    return np.concatenate([a + p, a - p]), np.concatenate([b + q, b - q])


def error(N, seed=1):
    g = noise(seed, 2 * N).astype(f32)
    re, im = g[::2], g[1::2]
    X, Y = single(re, im)
    Z = np.fft.fft(re.astype(float) + 1j * im.astype(float))
    return float(np.linalg.norm(X.astype(float) + 1j * Y.astype(float) - Z) / np.linalg.norm(Z))


def bound(t, u=U, mu=U):
    g = 2 * u / (1 - 2 * u)
    eta = t * (mu + (1 + mu) * (math.sqrt(2) * g * (1 + u) + u))
    return eta / (1 - eta)


TS = range(4, 17)
ERR = {t: error(2 ** t) for t in TS}
assert max(ERR.values()) < 1.65e-7
assert abs(bound(16) - 4.6e-6) < 0.05e-6
assert all(U / 2 < ERR[t] < t * U < bound(t) for t in TS), ERR
ALT = ("Relative error against the length, 2 to the 4 up to 2 to the 16, with logarithmic axes. The dots rise slowly from "
       "about 0.7 to about 1.6 times ten to the minus 7, just above the dotted line of the unit roundoff, and stay below "
       "the dashed line, which is below the solid line of the bound.")


@figure("c6-fftp-rounding", size=(FULL * 0.95, 2.5), aspect="auto", alt=ALT)
def rounding(c):
    lo, hi = -8, -5
    c.axes(4, 16, lo, hi, xlabel="N", ylabel="", origin=(3.6, lo), xticks=range(4, 17, 2), over=0.0, zero="",
           xticklabels=["2^{%d}" % t for t in range(4, 17, 2)], yticks=range(lo, hi + 1),
           yticklabels=["10^{%d}" % j for j in range(lo, hi + 1)])
    s = [4 + 0.1 * i for i in range(121)]
    c.polyline([(t, math.log10(bound(t))) for t in s], color="ink", width=1.0)
    c.polyline([(t, math.log10(t * U)) for t in s], color="ink", width=0.8, dash="dashed")
    c.polyline([(4, math.log10(U)), (16, math.log10(U))], color="ink", width=0.8, dash="dotted")
    for t in TS:
        c.point((t, math.log10(ERR[t])), color="accent", r=2.0)
    c.text((10, math.log10(bound(10)) + 0.05), "bound", pos="above", size="footnotesize")
    c.label((16, math.log10(U)), "u", pos="right", size="footnotesize")
    c.label((16, math.log10(16 * U)), r"u \log_2 N", pos="right", size="footnotesize")
