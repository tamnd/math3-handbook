"""N11, Chapter 12, fig:esy-density. The scaled energy E(x, r) for n = 3 on logarithmic axes.

(a) For x/|x|: E(0, r) = 8 pi, and E(e, r) = (4 pi/r)(r - (1 - r^2)/2 ln((1 + r)/(1 - r))) at a point with |e| = 1.
(b) For x |x|^(-gamma): E(0, r) = 4 pi (2 + (1 - gamma)^2)/(3 - 2 gamma) r^(2 - 2 gamma). The program checks the formula
for E(e, r) by a sum over spheres around 0 and the values of the table in the text.
"""

import math

from mhb.figlib import FULL, figure

G = 1.5 * (1 - 1 / math.sqrt(17))
FRONT = 4 * math.pi * (2 + (1 - G) ** 2) / (3 - 2 * G)


def regular(r):
    if r < 0.02:                # the series 4 pi (2 r^2/3 + 2 r^4/15 + ...), the formula loses digits
        return 4 * math.pi * (2 * r * r / 3 + 2 * r ** 4 / 15)
    return 4 * math.pi / r * (r - (1 - r * r) / 2 * math.log((1 + r) / (1 - r)))


def by_sum(r, m=20000):
    """The part of the sphere |y| = s in B_r(e) has the area 2 pi s^2 (1 - (1 + s^2 - r^2)/(2 s))."""
    t = 0.0
    for i in range(m):
        s = 1 - r + 2 * r * (i + 0.5) / m
        t += 2 / s ** 2 * 2 * math.pi * s * s * (1 - (1 + s * s - r * r) / (2 * s))
    return t * 2 * r / m / r


for R, V in ((0.5, 2.212), (0.25, 0.530), (0.125, 0.131)):
    assert abs(regular(R) - V) < 6e-4 and abs(by_sum(R) - regular(R)) < 1e-4
assert abs(regular(0.0201) / regular(0.0199) - (201 / 199) ** 2) < 1e-4
assert abs(FRONT - 34.86) < 5e-3 and abs(FRONT * 0.5 ** (2 - 2 * G) - 42.11) < 5e-3

ALT = ("Two pictures on logarithmic axes, with the radius from 0.001 to 1. (a) A horizontal line at 25, and a "
       "straight line that falls to the left with the slope 2. (b) A straight line that rises slowly to the left, "
       "from 35 to 229.")


@figure("n11-esy-density", size=(FULL * 0.95, 2.4), panels=2, aspect="auto", alt=ALT)
def draw(one, two):
    lg = math.log10
    ticks = dict(xticks=[-3, -2, -1, 0], xticklabels=["10^{-3}", "10^{-2}", "0.1", "1"])
    one.axes(-3, 0, -5, 2.2, xlabel="r", ylabel="E", origin=(-3, -5), yticks=[-4, -2, 0, 2],
             yticklabels=["10^{-4}", "0.01", "1", "100"], over=0.12, **ticks)
    one.segment((-3, lg(8 * math.pi)), (0, lg(8 * math.pi)), color="accent", width=1.5)
    xs = [-2.9 + 2.9 * i / 200 for i in range(200)]
    one.path([(x, lg(regular(10 ** x))) for x in xs], color="ink", width=1.4)
    one.label((-1.5, lg(8 * math.pi)), r"E(0, r) = 8\pi", pos="below", color="accent", size="footnotesize")
    one.label((-1.2, lg(regular(10 ** -1.2))), r"E(x, r), \ |x| = 1", pos="below right", size="footnotesize")
    two.axes(-3, 0, 0, 3, xlabel="r", ylabel="E", origin=(-3, 0), yticks=[0, 1, 2, 3],
             yticklabels=["1", "10", "100", "10^3"], over=0.12, **ticks)
    two.segment((-3, lg(FRONT * 1e-3 ** (2 - 2 * G))), (0, lg(FRONT)), color="accent", width=1.5)
    two.label((-1.5, lg(FRONT * 10 ** (-1.5 * (2 - 2 * G)))), r"E(0, r) = 34.86 \, r^{2 - 2\gamma}", pos="above right",
              color="accent", size="footnotesize")
