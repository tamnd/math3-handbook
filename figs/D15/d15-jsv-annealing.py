"""D15, Chapter 12, fig:jsv-annealing. The schedule of thm:jsv-annealing for the 3 by 3 matrix J - I.

The edges keep the activity 1. The three pairs (u, u), the non-edges, get lambda_i = max{r^i, 1/6} with
r = 2^(-1/6), so T = ceil(6 log_2 6) = 16 phases, and lambda_15 = 2^(-5/2) > 1/6 > lambda_16 before the floor.
The program computes the ideal weights exactly by permutations at each phase: w*(u, u) = Z/(l^2 + 1) and
w*(u, v) = Z/(l + 1) for u != v, with Z = l^3 + 3 l + 2 and l = lambda_i. It checks these formulas, the start
w* = 3 = n, that each phase moves every w* by a factor of at most sqrt 2 (in fact at most 1.06), and the end values
Z_16 = 1/216 + 5/2 and w* = 2.4369 and 2.1468.
"""

import itertools
import math
from fractions import Fraction

from mhb.figlib import FULL, figure, style

N = 3
R = 2 ** (-1 / 6)
ZETA = 1 / 6
T = math.ceil(2 * N * math.log2(1 / ZETA))
assert T == 16 and R ** 15 > ZETA > R ** 16
LAMS = [max(R ** i, ZETA) for i in range(T + 1)]
assert LAMS[-1] == ZETA


def per(rows, cols, l):
    s = 0.0
    for p in itertools.permutations(cols):
        t = 1.0
        for i, j in zip(rows, p):
            t *= l if i == j else 1.0
        s += t
    return s


def wstar(l):
    z = per(range(N), range(N), l)
    d = z / per([1, 2], [1, 2], l)
    o = z / per([1, 2], [0, 2], l)
    assert abs(z - (l ** 3 + 3 * l + 2)) < 1e-12
    assert abs(d - z / (l * l + 1)) < 1e-12 and abs(o - z / (l + 1)) < 1e-12
    return d, o


WS = [wstar(l) for l in LAMS]
assert WS[0] == (3.0, 3.0)
for a, b in zip(WS, WS[1:]):
    for x, y in zip(a, b):
        assert 2 ** -0.5 <= y / x <= 2 ** 0.5 and max(x / y, y / x) < 1.06
assert Fraction(1, 216) + Fraction(5, 2) == Fraction(541, 216)
assert abs(per(range(N), range(N), ZETA) - 541 / 216) < 1e-12
assert abs(WS[-1][0] - 2.4369) < 1e-4 and abs(WS[-1][1] - 2.1468) < 1e-4

SX = 0.17
LY = 0.62
WX0, WY = 3.6, 1.55


def lp(i, l):
    return (SX * i, LY * (math.log2(l) + 2.7))


def wp(i, w):
    return (WX0 + SX * i, WY * (w - 2.0))


ALT = ("Two plots side by side, each with the phase i from 0 to 16 across. Left: the activity of the non-edges on "
       "a logarithmic scale with the marks 1, 1/2 and 1/4. The 17 dots fall on a straight line from 1 at "
       "i = 0 and end at 1/6 at i = 16, where a dashed line marks the floor 1/6. Right: the ideal weights, on a "
       "scale from 2 to 3. Two rows of dots start together at 3 at i = 0 and fall slowly: the weights w*(u, u) "
       "end near 2.44, and the weights w*(u, v) with u not v end near 2.15.")


@figure("d15-jsv-annealing", size=(0.95 * FULL, 1.9), alt=ALT)
def draw(c):
    # left panel
    c.path([lp(0, 2 ** -2.7), lp(17.5, 2 ** -2.7)], color="ink", width=style.AXIS, arrow="->")
    c.path([lp(0, 2 ** -2.7), lp(0, 1.5)], color="ink", width=style.AXIS, arrow="->")
    for l, t in ((1, "1"), (0.5, r"\tfrac12"), (0.25, r"\tfrac14")):
        c.tick(lp(0, l), (1, 0))
        c.label(lp(0, l), t, pos="left", size="scriptsize", gap=2.6)
    c.segment(lp(0, ZETA), lp(16.5, ZETA), color="muted", width=style.CTRL, dash="dashed")
    c.label(lp(16.6, ZETA), r"\tfrac16", pos="right", size="scriptsize", gap=2.0)
    for i in (0, 8, 16):
        c.tick(lp(i, 2 ** -2.7), (0, 1))
        c.label(lp(i, 2 ** -2.7), str(i), pos="below", size="scriptsize", gap=2.6)
    for i, l in enumerate(LAMS):
        c.point(lp(i, l), r=1.5, color="series1")
    c.label(lp(17.5, 2 ** -2.7), "i", pos="right", size="footnotesize", gap=2.0)
    c.label(lp(0, 1.5), r"\lambda_i(u, u)", pos="above", size="footnotesize", gap=2.0)
    # right panel
    c.path([wp(0, 2.0), wp(17.5, 2.0)], color="ink", width=style.AXIS, arrow="->")
    c.path([wp(0, 2.0), wp(0, 3.3)], color="ink", width=style.AXIS, arrow="->")
    for w in (2.0, 2.5, 3.0):
        c.tick(wp(0, w), (1, 0))
        c.label(wp(0, w), f"{w:g}", pos="left", size="scriptsize", gap=2.6)
    for i in (0, 8, 16):
        c.tick(wp(i, 2.0), (0, 1))
        c.label(wp(i, 2.0), str(i), pos="below", size="scriptsize", gap=2.6)
    for i, (d, o) in enumerate(WS):
        c.point(wp(i, d), r=1.5, color="series2")
        c.point(wp(i, o), r=1.5, color="series3")
    c.label(wp(17.5, 2.0), "i", pos="right", size="footnotesize", gap=2.0)
    c.label(wp(0, 3.3), r"w^*_i", pos="above", size="footnotesize", gap=2.0)
    c.label(wp(10, WS[10][0]), r"w^*(u, u)", pos="above", size="scriptsize", gap=4.0, color="series2")
    c.label(wp(10, WS[10][1]), r"w^*(u, v)", pos="below", size="scriptsize", gap=4.0, color="series3")
