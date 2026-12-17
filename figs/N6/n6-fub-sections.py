"""N6, Chapter 7, fig:fub-sections. Sections of a set and of a rectangle.

Left: a set E in the plane, the region between the curves y = 0.3 + 0.7 exp(-((x - 1.1)/0.3)^2) and
y = 1.6 - 0.3 (x - 1)^2 over 0.2 <= x <= 2. Its vertical section E_x at x = 1.6 lies on the vertical line through x, and its horizontal section
E^y at y = 0.8 on the horizontal line through y. Both are drawn thick, and E_x is also drawn on the y axis and E^y on
the x axis, since a section is a subset of a factor. Right: a rectangle A x B with A = [0.4, 1.0] u [1.4, 1.9] and
B = [0.5, 1.3]. A vertical section is B or empty, and a horizontal section is A or empty.

The program checks that the lower curve stays below the upper one on [0.2, 2], so E is a region between two graphs,
and computes the ends of E^y from a grid of 20000 points: E^y is two intervals, cut by the bump of the lower curve.
"""

import math

from mhb.figlib import FULL, figure


def lo(x):
    return 0.3 + 0.7 * math.exp(-(((x - 1.1) / 0.3) ** 2))


def hi(x):
    return 1.6 - 0.3 * (x - 1) ** 2


X0, X1 = 0.2, 2.0
assert all(lo(X0 + (X1 - X0) * i / 500) < hi(X0 + (X1 - X0) * i / 500) - 0.3 for i in range(501))
XV, YH = 1.6, 0.8
N = 20000
inside = [X0 + (X1 - X0) * (i + 0.5) / N for i in range(N)]
inside = [x for x in inside if lo(x) < YH < hi(x)]
ends = []
for x in inside:
    if not ends or x - ends[-1][1] > 2 * (X1 - X0) / N:
        ends.append([x, x])
    else:
        ends[-1][1] = x
assert len(ends) == 2, ends
A = [(0.4, 1.0), (1.4, 1.9)]
B = (0.5, 1.3)

ALT = ("Two panels. Left: a region between a lower curve with a bump and an arched upper curve. A vertical line through x "
       "meets it in one thick segment, which is copied onto the y axis, and a horizontal line through y meets it in "
       "two thick segments, copied onto the x axis. Right: two rectangles side by side with the same height, the "
       "product of a set A of two intervals and an interval B. A vertical line meets them in B or not at all; a "
       "horizontal line meets them in A or not at all.")


@figure("n6-fub-sections", size=(FULL, 2.1), panels=2, alt=ALT)
def sections(a, b):
    xs = [X0 + (X1 - X0) * i / 300 for i in range(301)]
    a.axes(0, 2.2, 0, 1.75, xlabel="x", ylabel="y", xticks=[XV], yticks=[YH], xticklabels=["x"],
           yticklabels=["y"], over=0.15)
    a.region([(x, lo(x)) for x in xs] + [(x, hi(x)) for x in reversed(xs)], color="series1", k=0.82, edge="ink",
             width=0.6)
    a.helper((XV, 0), (XV, 1.75))
    a.helper((0, YH), (2.2, YH))
    a.segment((XV, lo(XV)), (XV, hi(XV)), color="series1", width=2.0)
    a.segment((0, lo(XV)), (0, hi(XV)), color="series1", width=2.4)
    for e0, e1 in ends:
        a.segment((e0, YH), (e1, YH), color="series2", width=2.0)
        a.segment((e0, 0), (e1, 0), color="series2", width=2.4)
    a.label((XV, hi(XV) - 0.05), "E_x", pos="above right", size="small")
    a.label((ends[1][1], YH), "E^y", pos="above right", size="small")
    a.label((0.5, 1.15), "E", pos="center", size="small")
    a.caption = "sections of $E$"
    b.axes(0, 2.2, 0, 1.75, xlabel="x", ylabel="y", xticks=(), yticks=(), over=0.15)
    for x0, x1 in A:
        b.region([(x0, B[0]), (x1, B[0]), (x1, B[1]), (x0, B[1])], color="series1", k=0.82, edge="ink", width=0.6)
        b.segment((x0, 0), (x1, 0), color="series2", width=2.4)
    b.segment((0, B[0]), (0, B[1]), color="series1", width=2.4)
    b.label((1.15, 0), "A", pos="below", size="small")
    b.label((0, 0.9), "B", pos="left", size="small")
    for x, ok in ((0.7, True), (1.2, False)):
        b.helper((x, 0), (x, 1.6))
        if ok:
            b.segment((x, B[0]), (x, B[1]), color="series1", width=2.0)
    b.label((1.2, 1.6), r"\emptyset", pos="above", size="small")
    b.label((0.7, 1.6), "B", pos="above", size="small")
    b.caption = r"sections of $A \times B$"
