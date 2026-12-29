"""D9, Chapter 8, fig:shth-factor. The function h(p) = p ln(1/p) on (0, 1) (solid), with its maximum 1/e at p = 1/e
and the value (ln 2)/2 at p = 1/2, and the function w(p) = p (1 - p) ln(1/min(p, 1 - p)) of the proof of the
theorem of Friedgut and Kalai (dashed).

The program checks the two marked values, that h increases on (0, 1/e] and decreases on [1/e, 1), that w <= h on
(0, 1/2], that w is symmetric about 1/2, and that w <= (ln 2)/2 on [1/2, 3/4], as Section 8.5 uses.
"""

import math

from mhb.figlib import figure, style


def h(p):
    return p * math.log(1 / p)


def w(p):
    return p * (1 - p) * math.log(1 / min(p, 1 - p))


GRID = [i / 1000 for i in range(1, 1000)]
E = 1 / math.e
assert abs(h(E) - E) < 1e-15 and abs(h(0.5) - math.log(2) / 2) < 1e-15
assert all(h(a) < h(b) for a, b in zip(GRID, GRID[1:]) if b <= E)
assert all(h(a) > h(b) for a, b in zip(GRID, GRID[1:]) if a >= E)
assert all(w(p) <= h(p) + 1e-15 for p in GRID if p <= 0.5)
assert all(abs(w(p) - w(1 - p)) < 1e-12 for p in GRID)
assert all(w(p) <= math.log(2) / 2 + 1e-15 for p in GRID if 0.5 <= p <= 0.75)

ALT = ("Two curves against p from 0 to 1. The solid curve p ln(1/p) rises from 0 to its highest point 1/e at p = "
       "1/e, which is marked, then falls to 0 at 1; the point (1/2, ln 2 / 2) is marked on it. The dashed curve w "
       "lies below the solid one up to about p = 0.7 and above it after that; it is symmetric about 1/2 and has "
       "two humps.")


@figure("d9-shth-factor", size=(3.8, 2.4), aspect="auto", alt=ALT)
def factor(c):
    c.axes(0, 1, 0, 0.4, xlabel="p", ylabel="", xticks=[0, 0.5, 1], yticks=[0, 0.2], over=0.03)
    c.curve([(0, 0)] + [(p, h(p)) for p in GRID] + [(1, 0)], color="series1", width=style.CURVE)
    c.curve([(0, 0)] + [(p, w(p)) for p in GRID] + [(1, 0)], color="series2", width=style.VECTOR,
            dash="dashed")
    c.point((E, E), r"1/e", pos="above", r=1.8)
    c.point((0.5, math.log(2) / 2), r"\tfrac{1}{2}\ln 2", pos="above right", r=1.8)
    c.label((0.62, h(0.62)), r"p \ln(1/p)", pos="above right", color="series1", size="footnotesize")
    c.label((0.5, w(0.5)), r"w", pos="below", color="series2", size="footnotesize")
