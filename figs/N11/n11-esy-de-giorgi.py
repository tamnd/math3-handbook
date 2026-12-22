"""N11, Chapter 12, fig:esy-de-giorgi. The field x |x|^(-gamma) for n = 3 on a plane, and its length against r.

The program checks the number gamma by gamma (n - gamma) ((2n - 2)^2 + 1) = n^2 (n - 1)^2. The arrows are drawn with
0.17 times their length, from the points of three circles and more.
"""

import math

from mhb.figlib import FULL, figure

N = 3
G = N / 2 * (1 - 1 / math.sqrt((2 * N - 2) ** 2 + 1))
assert abs(G * (N - G) * ((2 * N - 2) ** 2 + 1) - N ** 2 * (N - 1) ** 2) < 1e-9 and abs(G - 1.1362) < 5e-5
SCALE = 0.17
RINGS = [(0.03, 6), (0.29, 10), (0.55, 16), (0.81, 24)]
LEN = [SCALE * r ** (1 - G) for r, _ in RINGS]
assert all(a > b for a, b in zip(LEN, LEN[1:]))

ALT = ("(a) Arrows in a disk. They all point away from the center, and they are a little longer near the center. "
       "(b) A curve over the interval from 0 to 1. It is 1 at the right end and rises to infinity at 0. A dashed line goes from 0 "
       "to the same right end.")


@figure("n11-esy-de-giorgi", size=(FULL * 0.95, 2.5), panels=2, aspect="auto", alt=ALT)
def draw(one, two):
    one.aspect = "equal"
    one.view(-1.06, 1.06, -1.06, 1.06)
    one.circle((0, 0), 1, color="muted", width=0.7)
    for (r, m), d in zip(RINGS, LEN):
        for k in range(m):
            a = 2 * math.pi * (k + 0.5) / m
            p = (math.cos(a), math.sin(a))
            one.arrow((r * p[0], r * p[1]), ((r + d) * p[0], (r + d) * p[1]), color="accent", width=0.9)
    one.point((0, 0), r=1.6, color="ink")
    two.axes(0, 1, 0, 2.4, xlabel="r", ylabel="|u|", xticks=[0.5, 1], yticks=[1, 2], over=0.08)
    rs = [2.4 ** (1 / (1 - G)) * (1 / 2.4 ** (1 / (1 - G))) ** (i / 300) for i in range(301)]
    two.path([(r, r ** (1 - G)) for r in rs], color="accent", width=1.5)
    two.segment((0, 0), (1, 1), color="ink", width=1.0, dash="dashed")
    two.label((0.45, 0.45 ** (1 - G)), r"r^{1 - \gamma}", pos="above", color="accent")
    two.label((0.55, 0.55), "r", pos="below right")
