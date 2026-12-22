"""G6, Chapter 4, fig:hodg-energy. Energies of functions on the disc with the boundary values cos(2 theta).

(a) E(v_t) = 2 pi (1 + t^2) for v_t = r^2 cos(2 theta) + t (1 - r^2). (b) The energy pi (k^2 + 4)/(2k) of
r^k cos(2 theta). The program checks both formulas by integrating |grad|^2 over the disc numerically, and that the least
value is 2 pi, at t = 0 and at k = 2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 4000
R = (np.arange(N) + 0.5) / N
TH = 2 * math.pi * np.arange(16) / 16


def energy(ur, ut):
    """The integral of u_r^2 + (u_theta/r)^2 over the disc, from functions of r and theta."""
    return sum(np.sum((ur(R, t) ** 2 + (ut(R, t) / R) ** 2) * R) for t in TH) / N * 2 * math.pi / len(TH)


def ea(t):
    return 2 * math.pi * (1 + t * t)


def eb(k):
    return math.pi * (k * k + 4) / (2 * k)


for t in (-1.0, 0.0, 0.6):
    e = energy(lambda r, a: 2 * r * np.cos(2 * a) - 2 * t * r, lambda r, a: -2 * r ** 2 * np.sin(2 * a))
    assert abs(e - ea(t)) < 1e-4
for k in (1.0, 2.0, 3.5):
    e = energy(lambda r, a: k * r ** (k - 1) * np.cos(2 * a), lambda r, a: -2 * r ** k * np.sin(2 * a))
    assert abs(e - eb(k)) < 1e-3
KS = np.linspace(0.62, 6, 160)
assert min(eb(k) for k in KS) >= eb(2) == 2 * math.pi

ALT = ("Two graphs. (a) A parabola over t with its lowest point 2 pi at t = 0. (b) A curve over k that falls steeply, has "
       "its lowest point 2 pi at k = 2, and then rises slowly.")


@figure("g6-hodg-energy", size=(FULL * 0.9, 1.75), panels=2, aspect="auto", share=False, alt=ALT)
def plot(a, b):
    a.axes(-1.1, 1.1, 0, 13, xlabel="t", ylabel="", xticks=[-1, 1], yticks=[], over=0.12)
    a.curve([(t, ea(t)) for t in np.linspace(-1, 1, 81)], color="series1")
    a.point((0, 2 * math.pi), r=1.8)
    a.label((0, 2 * math.pi), r"2\pi", pos="below right", size="footnotesize")
    a.label((0.62, 11.6), "E(v_t)", pos="left", size="footnotesize", color="series1")
    b.axes(0, 6, 0, 13, xlabel="k", ylabel="", xticks=[2, 4, 6], yticks=[], over=0.35)
    b.curve([(k, eb(k)) for k in KS], color="series2")
    b.segment((2, 0), (2, 2 * math.pi), color="muted", width=0.5, dash="dashed")
    b.point((2, 2 * math.pi), r=1.8)
    b.label((2, 2 * math.pi), r"2\pi", pos="above", size="footnotesize")
    b.label((3.4, 10.4), r"\pi \, \frac{k^2 + 4}{2k}", pos="center", size="footnotesize", color="series2")
