"""S20, Chapter 11, fig:igs-parabola (03-igs-pictures.md).

The parabola y = x^2 and the chord from x = -1 to x = 1 (the line y = 1). (a) The first triangle with vertices at
x = -1, 0, 1 on the parabola. (b) The same triangle and the two triangles of step 2, with vertices at x = -1, -1/2, 0
and x = 0, 1/2, 1. The asserts check with the shoelace formula that the areas are 1 and 1/8, that is (q - p)^3/8,
and that 4/3 of the first triangle is (q - p)^3/6.
"""
from fractions import Fraction as Q

from mhb.figlib import FULL, figure


def P(x):
    return (x, x * x)


def area(p):
    return abs(sum(p[i][0] * p[(i + 1) % 3][1] - p[(i + 1) % 3][0] * p[i][1] for i in range(3))) / 2


T1 = [P(Q(-1)), P(Q(0)), P(Q(1))]
T2 = [[P(Q(-1)), P(Q(-1, 2)), P(Q(0))], [P(Q(0)), P(Q(1, 2)), P(Q(1))]]
assert area(T1) == Q(2) ** 3 / 8 == 1
assert all(area(t) == Q(1) ** 3 / 8 for t in T2)
assert Q(4, 3) * area(T1) == Q(2) ** 3 / 6


def fl(t):
    return [(float(x), float(y)) for x, y in t]


@figure("s20-igs-parabola", size=(FULL * 0.9, 1.9), panels=2, aspect="auto", alt="Two copies of the parabola y equals x squared, cut by the horizontal chord y equals 1. Left: one triangle with its top corners at the ends of the chord and its bottom corner at the lowest point of the parabola, marked with area 1. Right: the same triangle and two small triangles in the gaps beside it, each marked one eighth.")
def parabola(c1, c2):
    for c in (c1, c2):
        c.function(lambda x: x * x, -1.25, 1.25, color="ink", width=1.0)
        c.segment((-1.25, 1), (1.25, 1), color="muted", width=0.6)
        c.region(fl(T1), color="accent", k=0.45, edge="ink", width=0.6)
        c.label((0, 0.62), "1", pos="center", size="footnotesize", color="white")
        c.point((-1, 1), color="ink")
        c.point((1, 1), color="ink")
        c.label((-1, 1), "-1", pos="above right", size="footnotesize")
        c.label((1, 1), "1", pos="above left", size="footnotesize")
    for t in T2:
        c2.region(fl(t), color="accent", k=0.8, edge="ink", width=0.6)
    c2.label((-0.82, 0.62), "\\tfrac18", pos="left", size="footnotesize")
    c2.label((0.82, 0.62), "\\tfrac18", pos="right", size="footnotesize")
