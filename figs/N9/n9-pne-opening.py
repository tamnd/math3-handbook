"""N9, Chapter 8, fig:pne-opening. Two energies in time: a rod that cools and a string that swings.

Both start with g(x) = sin(pi x) + (1/2) sin(3 pi x) on (0, 1), with the values 0 at the ends. The heat equation gives
(1/2) int u^2, the wave equation with u_t = 0 at the start gives (1/2) int (u_t^2 + u_x^2). Each is divided by its value
at t = 0. The program checks both formulas from the modes with sums over 400 points.
"""

import math

from mhb.figlib import WIDE, figure

PI = math.pi
MODES = ((1, 1.0), (3, 0.5))


def rod(t):
    return sum(b * b * math.exp(-2 * (k * PI) ** 2 * t) for k, b in MODES) / 1.25


def rod_sum(t):
    m = 400
    return sum(sum(b * math.exp(-(k * PI) ** 2 * t) * math.sin(k * PI * j / m) for k, b in MODES) ** 2
               for j in range(m)) / m / 2


def string_sum(t):
    m, total = 400, 0.0
    for j in range(m):
        x = (j + 0.5) / m
        ut = sum(-b * k * PI * math.sin(k * PI * t) * math.sin(k * PI * x) for k, b in MODES)
        ux = sum(b * k * PI * math.cos(k * PI * t) * math.cos(k * PI * x) for k, b in MODES)
        total += (ut * ut + ux * ux) / 2 / m
    return total


for t in (0, 0.03, 0.1, 0.2):
    assert abs(rod_sum(t) / rod_sum(0) - rod(t)) < 1e-12
    assert abs(string_sum(t) - 13 * PI * PI / 16) < 1e-10
assert abs(rod(0.1) - 0.1111) < 5e-5

ALT = ("Two curves that start at the height 1 at t = 0. The horizontal line for the string stays at 1. The curve for "
       "the rod falls at once, is at 0.11 at t = 0.1 and close to 0 at t = 0.2.")


@figure("n9-pne-opening", size=(WIDE * 0.9, 2.1), aspect="auto", alt=ALT)
def opening(c):
    c.axes(0, 0.2, 0, 1.1, xlabel="t", ylabel="", xticks=[0.1, 0.2], yticks=[0.5, 1], over=0.008)
    c.function(lambda t: 1.0, 0, 0.2, n=2, color="series1", width=1.2)
    c.function(rod, 0, 0.2, n=300, color="series2", width=1.2)
    c.label((0.13, 1), "string", pos="below", size="footnotesize", color="series1", gap=3, math=False)
    c.label((0.05, rod(0.05)), "rod", pos="above right", size="footnotesize", color="series2", gap=3, math=False)
