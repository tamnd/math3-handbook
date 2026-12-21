"""N7, Chapter 9, fig:fred-spectrum. The spectra of two compact operators in the complex plane.

Left: the operator K of the string, with the kernel min(x, y) - xy on [0, 1], has the eigenvalues 1/(n^2 pi^2),
with the eigenfunctions sin(n pi x). Right: the diagonal operator on l^2 with the entries d_n = 0.85^n e^{i n pi/4}.
In both cases the spectrum is the set of the eigenvalues together with 0. The program checks the eigenvalue
equation of K for sin(n pi x) by a quadrature on 2001 points, and that |d_n| decreases to 0.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

NK = 8
ND = 40
EV = [1 / (n * n * math.pi ** 2) for n in range(1, NK + 1)]
D = [0.85 ** n * cmath.exp(1j * n * math.pi / 4) for n in range(1, ND + 1)]

xs = np.linspace(0, 1, 2001)
w = np.full(xs.size, 1 / 2000)
w[0] = w[-1] = 0.5 / 2000
kern = np.minimum.outer(xs, xs) - np.outer(xs, xs)
for n in (1, 2, 3):
    u = np.sin(n * math.pi * xs)
    assert np.max(np.abs(kern @ (w * u) - EV[n - 1] * u)) < 1e-6
assert all(abs(D[i + 1]) < abs(D[i]) for i in range(ND - 1)) and abs(D[-1]) < 0.002

ALT = ("Two panels in the complex plane. Left: dots on the positive real axis at 1/pi^2, about 0.101, then 0.025, "
       "0.011 and so on, crowding towards 0, which is marked by a hollow dot. Right: dots on a spiral that turns "
       "by an eighth of a turn and shrinks by the factor 0.85 at each step, from 0.85 e^{i pi/4} inwards to the "
       "hollow dot at 0.")


@figure("n7-fred-spectrum", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def spectrum(left, right):
    left.axes(-0.012, 0.118, -0.03, 0.03, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}",
              xticks=[0.05, 0.1], yticks=(), over=0.006, zero="")
    for v in EV:
        left.point((v, 0), r=1.5, color="series1")
    left.point((0, 0), r=1.6, hollow=True)
    left.label((EV[0], 0), r"\frac{1}{\pi^2}", pos="above", size="scriptsize", color="series1", gap=4)
    left.label((EV[1], 0), r"\frac{1}{4 \pi^2}", pos="above", size="scriptsize", color="series1", gap=4)
    left.caption = r"$\sigma(K)$"
    right.axes(-0.75, 0.75, -0.75, 0.75, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}",
               xticks=[0.5], yticks=[-0.5, 0.5], over=0.1, zero="")
    t = np.linspace(1, ND, 800)
    spiral = [(0.85 ** s * math.cos(s * math.pi / 4), 0.85 ** s * math.sin(s * math.pi / 4)) for s in t]
    right.path(spiral, color="muted", width=0.4)
    for z in D:
        right.point((z.real, z.imag), r=1.3, color="series2")
    right.point((0, 0), r=1.6, hollow=True)
    right.label((D[0].real, D[0].imag), "d_1", pos="right", size="scriptsize", color="series2", gap=3)
    right.caption = r"$d_n = 0.85^n e^{i n \pi / 4}$"
