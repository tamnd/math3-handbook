"""G8, Chapter 2, fig:lcc-error.

The error of alg:lcc-transport for one round of the circle at phi = 60 degrees on the unit sphere, against the number n of
steps, n = 4, 8, ..., 256, on two logarithmic scales, and the line of slope -4 through the last point.

In the coordinates (phi, theta) the equation of transport is s1' = sin phi cos phi s2, s2' = -cot phi s1, with
constant coefficients. The program solves it by the method of Runge and Kutta as examples/G8/connection does, from d_phi,
and takes the length of the difference to the exact value, the vector -d_phi. It checks the errors 9.879e-3 for n = 4 and
5.94e-10 for n = 256 of the Go program, and that each doubling of n divides the error by about 16.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

PHI = math.pi / 3
M = np.array([[0, math.sin(PHI) * math.cos(PHI)], [-math.cos(PHI) / math.sin(PHI), 0]])


def error(n):
    h, s = 2 * math.pi / n, np.array([1.0, 0.0])
    for _ in range(n):
        k1 = M @ s
        k2 = M @ (s + h / 2 * k1)
        k3 = M @ (s + h / 2 * k2)
        k4 = M @ (s + h * k3)
        s = s + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return math.hypot(s[0] + 1, s[1] * math.sin(PHI))


NS = [4, 8, 16, 32, 64, 128, 256]
ES = [error(n) for n in NS]
assert abs(ES[0] - 9.879e-3) < 1e-6 and abs(ES[-1] - 5.94e-10) < 1e-12, ES
assert all(15 < a / b < 17 for a, b in zip(ES[1:], ES[2:]))
ALT = ("A plot on two logarithmic scales. The error goes down from 10^-2 at 4 steps to below 10^-9 at 256 steps, along "
       "a straight line of slope -4.")


def at(n, e):
    return np.array([math.log2(n), (math.log10(e) + 10) * 0.42])


@figure("g8-lcc-error", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def plot(c):
    ys = [-10, -8, -6, -4, -2]
    c.axes(1.5, 8.2, 0, 3.6, xlabel="n", ylabel="", xticks=[math.log2(n) for n in NS], xticklabels=[str(n) for n in NS],
           yticks=[(y + 10) * 0.42 for y in ys], yticklabels=[f"10^{{{y}}}" for y in ys], origin=(1.5, 0.0), zero="",
           over=0.2)
    c.curve([at(n, ES[-1] * (256 / n) ** 4) for n in (3.6, 290)], color="muted", width=0.7)
    for n, e in zip(NS, ES):
        c.point(at(n, e), color="accent", r=2.0)
    c.label(at(24, ES[-1] * (256 / 24) ** 4), "n^{-4}", pos="above right", size="footnotesize", gap=4)
