"""G6, Chapter 4, fig:hodg-mollify. Averages of functions with a radial weight.

The weight is rho(z) = C exp(-1/(1 - |z|^2)) for |z| < 1, with C chosen so that its integral over the plane is 1, and
rho_eps(z) = rho(z/eps)/eps^2. (a) rho_eps along a line through the centre for eps = 1/2, 0.7 and 1. (b) A function of x
alone, a step plus a ramp, and its averages at the points of the real axis for eps = 0.25 and 0.6. (c) The averages of
Re(z^3 - z) at points of the real axis for eps = 0.25 and 0.6 are dots on the graph of x^3 - x. All averages are
computed by sums over a polar grid, and the program checks that those in (c) agree with the function.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

NR, NT = 200, 96
S = (np.arange(NR) + 0.5) / NR
T = 2 * math.pi * (np.arange(NT) + 0.5) / NT
W = np.exp(-1 / (1 - S ** 2)) * S
C = 1 / (W.sum() / NR * 2 * math.pi)
WEIGHT = np.repeat((C * W / NR * 2 * math.pi / NT)[:, None], NT, axis=1)
UNIT = S[:, None] * np.exp(1j * T[None, :])
assert abs(WEIGHT.sum() - 1) < 1e-12


def average(f, w, eps):
    return float(np.sum(WEIGHT * f(w + eps * UNIT)))


def rho(x, eps):
    r = abs(x) / eps
    return C * math.exp(-1 / (1 - r * r)) / eps ** 2 if r < 1 - 1e-9 else 0.0


def rough(z):
    x = z.real
    return np.where(x < -0.6, 0.0, np.where(x < 0.1, 1.0, np.clip(0.2 + (x - 0.1), 0, 1.1)))


def smooth(z):
    return (z ** 3 - z).real


PTS = np.linspace(-1.2, 1.2, 13)
for e in (0.25, 0.6):
    for x in PTS:
        assert abs(average(smooth, x, e) - (x ** 3 - x)) < 1e-12

ALT = ("Three panels. (a) Three bell-shaped curves with the same centre; the narrow one is the tallest. (b) A dashed "
       "graph with two jumps and a slope, and two smooth curves that round its corners, one more than the other. (c) The "
       "graph of a cubic with dots in two colours, all lying on it.")


@figure("g6-hodg-mollify", size=(FULL * 0.95, 1.7), panels=3, aspect="auto", share=False, alt=ALT)
def plot(a, b, c):
    top = rho(0, 0.5)
    a.axes(-1.1, 1.1, 0, top * 1.05, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[], over=0.12)
    for e, col in ((0.5, "series1"), (0.7, "series2"), (1.0, "series3")):
        a.curve([(x, rho(x, e)) for x in np.linspace(-e, e, 101)], color=col, width=1.0)
    a.label((0.24, rho(0.2, 0.5)), r"\varepsilon = \frac12", pos="right", size="footnotesize", color="series1")
    a.label((0.38, 1.12), r"\varepsilon = 0.7", pos="right", size="footnotesize", color="series2")
    a.label((0.68, 0.32), r"\varepsilon = 1", pos="above right", size="footnotesize", color="series3")
    b.axes(-1.3, 1.3, 0, 1.2, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[], over=0.14)
    for p in (((-1.3, 0), (-0.6, 0)), ((-0.6, 1), (0.1, 1)), ((0.1, 0.2), (1.0, 1.1)), ((1.0, 1.1), (1.3, 1.1))):
        b.segment(*p, color="ink", width=0.9, dash="dashed")
    XS = np.linspace(-1.3, 1.3, 131)
    for e, col in ((0.25, "series1"), (0.6, "series2")):
        b.curve([(x, average(rough, x, e)) for x in XS], color=col, width=1.0)
    c.axes(-1.3, 1.3, -0.75, 0.75, xlabel="x", ylabel="", xticks=[], yticks=[], over=0.14)
    c.curve([(x, x ** 3 - x) for x in np.linspace(-1.3, 1.3, 101)], color="ink", width=0.8)
    for n, x in enumerate(PTS):
        e = (0.25, 0.6)[n % 2]
        c.point((x, average(smooth, x, e)), r=1.5, color=("series1", "series2")[n % 2])
