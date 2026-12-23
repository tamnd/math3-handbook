"""G12, Chapter 7, fig:pewe-series.

The density of the angle after 2 and after 3 turns by 90 degrees about random axes: the exact density, the partial sums
of the character series with l <= 2 and l <= 8, and the density of Haar measure.

The program compares the exact densities with long partial sums (in the mean for 2 turns), and checks their total 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 4000
T = (np.arange(N) + 0.5) / N * math.pi
HAAR = (1 - np.cos(T)) / math.pi


def partial(n, L, t):
    s, chi = np.zeros_like(t), np.zeros_like(t)
    for l in range(L + 1):
        chi = chi + (1 if l == 0 else 2 * np.cos(l * t))
        r = math.sin((2 * l + 1) * math.pi / 4) / math.sin(math.pi / 4) / (2 * l + 1)
        s = s + (2 * l + 1) * r ** n * chi
    return s * (1 - np.cos(t)) / math.pi


def two(t):
    return np.sin(t / 2) / 2


def three(t):
    return math.sqrt(2) / 4 * np.minimum(t, math.pi / 2) * np.sin(t / 2)


for f, n, tol in ((two, 2, 0.02), (three, 3, 0.001)):
    assert abs(f(T).mean() * math.pi - 1) < 1e-6
    assert np.abs(f(T) - partial(n, 300, T)).mean() * math.pi < tol
assert abs(np.abs(two(T) - HAAR).mean() * math.pi / 2 - 0.1154) < 5e-5
assert abs(np.abs(three(T) - HAAR).mean() * math.pi / 2 - 0.0537) < 5e-5
ALT = ("Two graphs over the angles from 0 to 180 degrees. In the left one the partial sums swing around the exact curve, "
       "and the dashed Haar curve is far away. In the right one all curves are close together.")
X, Y = 3.1 / math.pi, 3.4


@figure("g12-pewe-series", size=(FULL, 2.35), panels=2, alt=ALT)
def picture(l, r):
    t = np.linspace(0, math.pi, 200)
    for c, f, n in ((l, two, 2), (r, three, 3)):
        c.axes(0, X * math.pi, 0, Y * 2 / math.pi, xlabel=r"\theta", ylabel="",
               xticks=[X * math.pi / 2, X * math.pi], xticklabels=[r"90^\circ", r"180^\circ"], yticks=[Y / math.pi],
               yticklabels=[r"\frac1\pi"], over=0.25)
        for L, w in ((2, 0.6), (8, 0.6)):
            c.path(list(zip(X * t, Y * partial(n, L, t))), color="ink", width=w)
        c.path(list(zip(X * t, Y * (1 - np.cos(t)) / math.pi)), color="muted", width=1.0, dash="dashed")
        c.curve(list(zip(X * t, Y * f(t))), width=1.7)
        c.caption = f"after {n} turns"
