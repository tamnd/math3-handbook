"""N12, Chapter 4, fig:spub-computing. The error of the heat semigroup computed with the FFT on a periodic box.

u(x) = exp(-pi x^2) is sampled at N = 512 points of the box [-L/2, L/2), and e^{t Delta} u is computed as the
multiplier exp(-4 pi^2 t xi^2) between an FFT and an inverse FFT. The exact solution on the line is
(1 + 4 pi t)^{-1/2} exp(-pi x^2 / (1 + 4 pi t)). (a) log10 of the largest error over the grid for 0 <= t <= 1 and
L = 10, 20, 40, with the image error (1 + 4 pi t)^{-1/2} exp(-pi L^2 / (4 (1 + 4 pi t))) dashed. (b) log10 of the
error over the box L = 10 at t = 1. The program checks that the computed error matches the image error for L = 10
and L = 20 at t = 1 (about 8e-4 and 2e-11), and that for L = 40 only rounding, below 1e-13, remains.
"""

import numpy as np

from mhb.figlib import FULL, figure

N = 512
FLOOR = -17.0


def exact(x, t):
    s = 1 + 4 * np.pi * t
    return np.exp(-np.pi * x * x / s) / np.sqrt(s)


def computed(length, t):
    x = -length / 2 + length * np.arange(N) / N
    xi = np.fft.fftfreq(N, d=length / N)
    v = np.fft.ifft(np.exp(-4 * np.pi ** 2 * t * xi * xi) * np.fft.fft(exact(x, 0.0))).real
    return x, v


def image(length, t):
    s = 1 + 4 * np.pi * t
    return np.exp(-np.pi * length * length / (4 * s)) / np.sqrt(s)


def log10(e):
    return max(float(np.log10(max(e, 1e-300))), FLOOR)


TS = np.linspace(0, 1, 101)
ERR = {}
for L in (10, 20, 40):
    ERR[L] = []
    for t in TS:
        x, v = computed(L, t)
        ERR[L].append(float(np.abs(v - exact(x, t)).max()))
e10, e20 = ERR[10][-1], ERR[20][-1]
assert 7e-4 < e10 < 9e-4 and abs(e10 / image(10, 1.0) - 1) < 0.01
assert 1.5e-11 < e20 < 3e-11 and abs(e20 / image(20, 1.0) - 1) < 0.01
assert max(ERR[40]) < 1e-13
XB, VB = computed(10, 1.0)
EB = np.abs(VB - exact(XB, 1.0))
assert EB[0] == EB.max() and EB[N // 2] < 1e-9

ALT = ("Two panels on a log scale. Left: the largest error against t from 0 to 1 for boxes of length 10, 20 and 40. "
       "For L = 10 it climbs to about 10^-3, for L = 20 to about 10^-11, each along its dashed image-error curve; "
       "for L = 40 it stays at the rounding level near 10^-16. Right: the error across the box of length 10 at t = 1, "
       "a valley about 10^-10 deep in the middle rising to about 10^-3 at both edges.")


@figure("n12-spub-computing", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def computing(a, b):
    a.axes(0, 1, FLOOR, 0, xlabel="t", ylabel=r"\log_{10}", xticks=[0.5, 1], yticks=[-15, -10, -5],
           origin=(0, FLOOR), zero="")
    for L, col in ((10, "series1"), (20, "series2"), (40, "series3")):
        a.curve([(t, log10(e)) for t, e in zip(TS, ERR[L])], color=col)
    for L in (10, 20):
        pts = [(t, log10(image(L, t))) for t in TS if image(L, t) > 1e-15]
        a.curve(pts, color="ink", width=0.7, dash="dashed")
    a.label((1, log10(e10)), "L = 10", pos="above left", size="scriptsize", color="series1")
    a.label((1, log10(e20)), "L = 20", pos="above left", size="scriptsize", color="series2")
    a.label((1, log10(ERR[40][-1])), "L = 40", pos="above left", size="scriptsize", color="series3")
    b.axes(-5, 5, FLOOR, 0, xlabel="x", ylabel=r"\log_{10}", xticks=[-5, 0, 5], yticks=[-15, -10, -5],
           origin=(-5, FLOOR), zero="")
    b.curve([(float(x), log10(float(e))) for x, e in zip(XB, EB)], color="series1")
    a.caption = "the largest error"
    b.caption = r"the error at $t = 1$, $L = 10$"
