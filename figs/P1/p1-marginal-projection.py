"""P1, Chapter 7, fig:jd-marginal-projection. A joint density and its two marginal densities.

X = min(U, V) and Y = max(U, V) for independent uniform U, V. The joint density is 2 on the triangle 0 < x < y < 1,
shaded, with 300 simulated pairs. Under the triangle the marginal density f_X(x) = 2(1 - x); to its left, turned by
a right angle, f_Y(y) = 2y. The program checks the marginals against the simulated pairs.
"""

import random

from mhb.figlib import figure, style, tint

rng = random.Random(7)
PAIRS = []
for _ in range(300):
    u, v = rng.random(), rng.random()
    PAIRS.append((min(u, v), max(u, v)))
assert all(x <= y for x, y in PAIRS)
assert abs(sum(x for x, _ in PAIRS) / 300 - 1 / 3) < 0.04 and abs(sum(y for _, y in PAIRS) / 300 - 2 / 3) < 0.04

S = 0.25            # the height of a density 1 in the margins
GAP = 0.12


def fx(x):
    return 2 * (1 - x)


def fy(y):
    return 2 * y


ALT = ("A unit square with the upper left triangle shaded and dotted with points. Below the square, a falling line "
       "from height 2 at x = 0 to 0 at x = 1. To the left of the square, turned on its side, a line that grows from "
       "0 at y = 0 to 2 at y = 1.")


@figure("p1-marginal-projection", size=(3.6, 2.9), alt=ALT)
def marg(c):
    c.region([(0, 0), (1, 1), (0, 1)], color="accent", k=0.8)
    c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted", width=style.GRID)
    c.segment((0, 0), (1, 1), color="muted", width=style.GRID, dash="dashed")
    for p in PAIRS:
        c.point(p, r=0.7, color="ink")
    base = -GAP
    c.segment((0, base), (1, base), color="ink", width=style.AXIS)
    c.region([(0, base), (1, base), (0, base - S * fx(0))], color="accent", k=0.6)
    c.function(lambda x: base - S * fx(x), 0, 1, color="accent", width=style.CURVE)
    c.label((0, base - S * fx(0)), "2", pos="left", size="footnotesize")
    c.label((0.55, base - S * fx(0.5)), "f_X", pos="below right", size="footnotesize")
    left = -GAP
    c.segment((left, 0), (left, 1), color="ink", width=style.AXIS)
    c.region([(left, 0), (left, 1), (left - S * fy(1), 1)], color="accent", k=0.6)
    c.curve([(left - S * fy(y / 50), y / 50) for y in range(51)], color="accent", width=style.CURVE)
    c.label((left - S * fy(1), 1), "2", pos="above", size="footnotesize")
    c.label((left - S * fy(0.45), 0.45), "f_Y", pos="left", size="footnotesize")
    c.label((1, 0), "x", pos="right", size="footnotesize")
    c.label((0, 1), "y", pos="above right", size="footnotesize")
    c.label((1, base), "1", pos="right", size="footnotesize")
