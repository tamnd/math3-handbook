"""S18, Chapter 5, fig:cmpd-split (02-cmpd-periods.md).

A square of side 1 + s/2, drawn with s = 0.6: the unit square, two strips s/2 by 1 and the corner (s/2)^2.
"""
from mhb.figlib import figure

s = 0.6
h = s / 2
assert abs((1 + h) ** 2 - (1 + s + s * s / 4)) < 1e-12


@figure("s18-cmpd-split", size=(2.6, 2.6), aspect="equal", alt="A square of side 1 plus s over 2 cut into four parts: a large square of area 1, two thin strips of area s over 2 along two sides, and a small corner square of area s squared over 4.")
def split(c):
    c.region([(0, 0), (1, 0), (1, 1), (0, 1)], color="light", k=0.5, edge="ink")
    c.region([(1, 0), (1 + h, 0), (1 + h, 1), (1, 1)], color="series2", k=0.75, edge="ink")
    c.region([(0, 1), (1, 1), (1, 1 + h), (0, 1 + h)], color="series2", k=0.75, edge="ink")
    c.region([(1, 1), (1 + h, 1), (1 + h, 1 + h), (1, 1 + h)], color="series1", k=0.6, edge="ink")
    c.label((0.5, 0.5), "1", pos="center")
    c.label((1 + h / 2, 0.5), r"\tfrac{s}{2}", pos="center")
    c.label((0.5, 1 + h / 2), r"\tfrac{s}{2}", pos="center")
    c.label((1 + h, 1 + h / 2), r"\tfrac{s^2}{4}", pos="right", color="series1")
    c.brace((1, -0.05), (0, -0.05), "1", size="footnotesize")
    c.brace((1 + h, -0.05), (1, -0.05), r"\tfrac{s}{2}", size="footnotesize")
    c.brace((-0.05, 0), (-0.05, 1), "1", size="footnotesize")
    c.brace((-0.05, 1), (-0.05, 1 + h), r"\tfrac{s}{2}", size="footnotesize")
