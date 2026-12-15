"""S18, Chapter 1, fig:dbl-halving (03-dbl-halving.md).

A square of side 4 (area 1) cut in half six times. Each cut splits the piece that is left, alternately with a
vertical and a horizontal cut. The pieces have areas 1/2, ..., 1/64, and a piece of 1/64 is left.
"""
from fractions import Fraction
from mhb.figlib import figure

S = 4.0
pieces = [((0, 0), (2, 4)), ((2, 2), (4, 4)), ((2, 0), (3, 2)), ((3, 1), (4, 2)), ((3, 0), (3.5, 1)),
          ((3.5, 0.5), (4, 1))]
left = ((3.5, 0), (4, 0.5))
areas = [Fraction((q[0] - p[0]) * (q[1] - p[1])).limit_denominator() / 16 for p, q in pieces]
assert areas == [Fraction(1, 2 ** k) for k in range(1, 7)]
assert sum(areas) + Fraction(1, 64) == 1


@figure("s18-dbl-halving", size=(2.4, 2.4), alt="A square cut into pieces. The left half is marked one half, the top right quarter one quarter, and smaller and smaller pieces in the bottom right corner are marked one eighth, one sixteenth, one thirty-second and one sixty-fourth. A last white piece of one sixty-fourth is left.")
def halving(c):
    for i, (p, q) in enumerate(pieces):
        c.region([p, (q[0], p[1]), q, (p[0], q[1])], color="accent", k=0.88 - 0.1 * i, edge="ink")
        mid = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        size = ["normalsize", "normalsize", "small", "footnotesize", "tiny", "tiny"][i]
        c.label(mid, rf"\tfrac{{1}}{{{2 ** (i + 1)}}}", pos="center", size=size)
    p, q = left
    c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], color="ink")
    c.polygon([(0, 0), (S, 0), (S, S), (0, S)], color="ink")
