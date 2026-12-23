"""N12, Chapter 5, fig:ston-opening. The free Schrödinger group on the Gaussian u = exp(-pi x^2).

With H = -d^2/dx^2, the transform of exp(-itH) u is exp(-pi (1 + 4 pi i t) xi^2), and eq:ston-free-gaussian gives the
density |exp(-itH) u|^2 = (1 + 16 pi^2 t^2)^{-1/2} exp(-2 pi x^2 / (1 + 16 pi^2 t^2)). (a) The density at t = 0, 0.1,
0.2 and 0.4. (b) The squared norm, which stays 1/sqrt 2, and the width (1 + 16 pi^2 t^2)^{1/2} for 0 <= t <= 0.4. The
program checks the formula against the multiplier exp(-4 pi^2 i t xi^2) applied with the FFT on a box of length 40
with 1024 points, and checks the area of each density by the trapezoid rule.
"""

import numpy as np

from mhb.figlib import FULL, figure

TIMES = (0.0, 0.1, 0.2, 0.4)


def density(x, t):
    s = 1 + 16 * np.pi ** 2 * t * t
    return np.exp(-2 * np.pi * x * x / s) / np.sqrt(s)


def width(t):
    return float(np.sqrt(1 + 16 * np.pi ** 2 * t * t))


N, L = 1024, 40.0
XG = -L / 2 + L * np.arange(N) / N
XI = np.fft.fftfreq(N, d=L / N)
U0 = np.exp(-np.pi * XG * XG)
for t in TIMES:
    v = np.fft.ifft(np.exp(-4j * np.pi ** 2 * t * XI * XI) * np.fft.fft(U0))
    exact = np.exp(-np.pi * XG * XG / (1 + 4j * np.pi * t)) / np.sqrt(1 + 4j * np.pi * t)
    assert np.abs(v - exact).max() < 1e-10
    assert abs(np.abs(v) ** 2 - density(XG, t)).max() < 1e-10
    assert abs(np.trapezoid(density(XG, t), XG) - 1 / np.sqrt(2)) < 1e-9
assert abs(width(0.4) - 5.125) < 2e-3

ALT = ("Two panels. Left: four bell curves centred at x = 0, for t = 0, 0.1, 0.2 and 0.4; the peak falls from 1 to "
       "about 0.2 while the curves widen. Right: against t from 0 to 0.4, a flat line at height 0.71 for the squared "
       "norm, and the width rising from 1 to about 5.1, close to a straight line after t = 0.1.")


@figure("n12-ston-opening", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def opening(a, b):
    a.axes(-3, 3, 0, 1.1, xlabel="x", ylabel="", xticks=[-2, 0, 2], yticks=[0.5, 1], origin=(-3, 0), zero="")
    for t, col in zip(TIMES, ("series1", "series2", "series3", "series4")):
        a.function(lambda x, t=t: float(density(x, t)), -3, 3, n=200, color=col)
    a.label((0, 1.0), "t = 0", pos="right", size="scriptsize", color="series1")
    a.label((0.55, float(density(0.55, 0.1))), "0.1", pos="right", size="scriptsize", color="series2")
    a.label((1.0, float(density(1.0, 0.2))), "0.2", pos="above right", size="scriptsize", color="series3")
    a.label((2.2, float(density(2.2, 0.4))), "0.4", pos="above", size="scriptsize", color="series4")
    b.axes(0, 0.4, 0, 6, xlabel="t", ylabel="", xticks=[0.2, 0.4], yticks=[1, 3, 5], over=0.03)
    b.curve([(0, 1 / np.sqrt(2)), (0.4, 1 / np.sqrt(2))], color="series1")
    b.function(width, 0, 0.4, n=100, color="series2")
    b.label((0.4, 1 / np.sqrt(2)), r"\lVert U(t) u \rVert^2", pos="above left", size="scriptsize", color="series1")
    b.label((0.25, width(0.25)), "width", pos="above left", size="scriptsize", color="series2", math=False)
    a.caption = r"$|e^{-itH} u|^2$"
    b.caption = "squared norm and width"
