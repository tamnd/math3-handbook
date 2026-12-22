"""G6, Chapter 2, fig:brc-puiseux. The three branches of y = x^(2/3) over the circle |x| = 1.

At x = e^(i theta) the three values are y_k = e^(2 i (theta + 2 pi k)/3), k = 0, 1, 2. The figure plots the imaginary
parts sin(2 (theta + 2 pi k)/3) for theta from 0 to 2 pi, in three series colours. The program checks that each value
is a cube root of x^2, that the three are distinct, and that at theta = 2 pi the branch k ends at the value where the
branch k + 1 (modulo 3) starts.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

TH = np.linspace(0, 2 * math.pi, 181)


def y(k, t):
    return cmath.exp(2j * (t + 2 * math.pi * k) / 3)


for t in TH[::20]:
    vals = [y(k, t) for k in range(3)]
    assert all(abs(v ** 3 - cmath.exp(1j * t) ** 2) < 1e-12 for v in vals)
    assert min(abs(vals[i] - vals[j]) for i in range(3) for j in range(i)) > 1
for k in range(3):
    assert abs(y(k, 2 * math.pi) - y((k + 1) % 3, 0)) < 1e-12

ALT = ("Three curves over the interval from 0 to 2 pi, the imaginary parts of the three branches, each in its own colour, "
       "between minus one and one. At 2 pi each curve ends at the height where the next curve starts at 0, so the three "
       "join into one closed curve after three turns.")


@figure("g6-brc-puiseux", size=(FULL * 0.7, 1.9), aspect="auto", alt=ALT)
def plot(ax):
    ax.axes(0, 2 * math.pi, -1.15, 1.15, xlabel="", ylabel=r"\operatorname{Im} y",
            xticks=[math.pi, 2 * math.pi], xticklabels=[r"\pi", r"2\pi"], yticks=[-1, 1], over=0.35)
    ax.label((2 * math.pi + 0.35, 0), r"\theta", pos="right", gap=3)       # past the tip, apart from 2 pi
    for k, col in enumerate(("series1", "series2", "series3")):
        ax.curve([(t, y(k, t).imag) for t in TH], color=col, width=1.1)
        ax.point((0, y(k, 0).imag), color=col, r=1.9)
        ax.point((2 * math.pi, y(k, 2 * math.pi).imag), color=col, r=1.9, hollow=True)
        t = 0.12 if k else 0.5                                          # y_1 above its curve, off the axis
        ax.label((t, y(k, t).imag), f"y_{k + 1}", pos="above right" if k else "above left", size="footnotesize",
                 color=col, halo=k > 0)
