"""N8, Chapter 4, fig:fwrk-heat. The temperature on the ring that starts as the square wave.

By eq:fwrk-heat-square, u(theta, t) = (4/pi) sum over odd k of e^{-k^2 t} sin(k theta)/k. The program sums the series
while e^{-k^2 t} >= 1e-18, and checks the values u(pi/2, t) = 1.00000, 0.99911 and 0.46835 for t = 0.01, 0.1 and 1,
and that every drawn value lies in [-1, 1], as the maximum principle of thm:fwrk-heat says.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

PI = math.pi
TS = ((0.01, "series1", "solid"), (0.1, "series2", "dashed"), (1.0, "series3", "dotted"))


def u(t):
    k = np.arange(1, 4001, 2)
    k = k[np.exp(-k * k * t) >= 1e-18]
    w = np.exp(-k * k * t) / k
    return lambda th: float(4 / PI * np.sum(w * np.sin(k * th)))


for (t, _, _), want in zip(TS, (1.00000, 0.99911, 0.46835)):
    assert round(u(t)(PI / 2), 5) == want
    assert max(abs(u(t)(th)) for th in np.linspace(-PI, PI, 2001)) <= 1 + 1e-12

ALT = ("On the interval from -pi to pi: the square wave, -1 on the left half and 1 on the right half, drawn thin, "
       "and the temperature at the times t = 0.01, 0.1 and 1. At t = 0.01 the curve is a square wave with rounded "
       "corners, at t = 0.1 the corners are rounder, and at t = 1 it is close to a sine wave of height 0.47. All "
       "curves stay between -1 and 1.")


@figure("n8-fwrk-heat", size=(FULL * 0.8, 2.0), aspect="auto", alt=ALT)
def heat(c):
    c.axes(-PI - 0.1, PI + 0.4, -1.4, 1.4, xlabel=r"\theta", ylabel="", xticks=[-PI, PI / 2, PI],
           xticklabels=["", r"\tfrac{\pi}{2}", r"\pi"], yticks=[-1, 1], yticklabels=["", "1"], over=0.3, zero="")
    c.label((-PI, 0), r"-\pi", pos="above", size="footnotesize", gap=2.6)      # below, the curves cross it
    c.label((0, -1), "-1", pos="right", size="footnotesize", gap=2.6)          # left of the axis the curves cross it
    c.path([(-PI, -1), (0, -1)], color="ink", width=0.4)
    c.path([(0, 1), (PI, 1)], color="ink", width=0.4)
    for t, col, dash in TS:
        c.function(u(t), -PI, PI, n=600, color=col, width=0.9, dash=dash)
    c.label((2.75, u(0.01)(2.75)), "t = 0.01", pos="above", size="scriptsize", color="series1", gap=4)
    c.label((0.45, u(0.1)(0.45)), "t = 0.1", pos="right", size="scriptsize", color="series2", gap=4)
    c.label((PI / 2, u(1.0)(PI / 2)), "t = 1", pos="below", size="scriptsize", color="series3", gap=3)
