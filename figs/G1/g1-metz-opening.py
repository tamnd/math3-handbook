"""G1, Chapter 10, fig:metz-opening. Nested balls in a metric space, and the half-open basis of the Sorgenfrey line.

Panel (a): an open set U of the plane, drawn as a smooth closed curve, a point x in it, and the circles
B(x, 2^{-n}) for n = 0, ..., 4 with the unit 1.6. The first circle leaves U and the others lie inside it, which the
program checks on sample points. Panel (b): the Sorgenfrey line, with the intervals [x, x + 2^{-n}) for n = 0, ..., 3
drawn one above the other; each has a solid left end at x and a hollow right end.
"""

import math

from mhb.figlib import FULL, figure

R0 = 1.6
U = [(2.2 * math.cos(t) + 0.25 * math.cos(3 * t), 1.25 * math.sin(t) + 0.15 * math.sin(2 * t))
     for t in [2 * math.pi * k / 120 for k in range(120)]]


def inside(p, poly):
    x, y = p
    n, c = len(poly), False
    for i in range(n):
        (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
            c = not c
    return c


def circle_pts(r, m=72):
    return [(r * math.cos(2 * math.pi * k / m), r * math.sin(2 * math.pi * k / m)) for k in range(m)]


assert not all(inside(p, U) for p in circle_pts(R0))
assert all(inside(p, U) for n in range(1, 5) for p in circle_pts(R0 / 2 ** n))
ALT = ("Two panels. Left: a rounded region U with a point x and five circles about x whose radii halve each time; "
       "the largest circle leaves U and the smaller four lie inside it. Right: a horizontal line with a point x and "
       "four half-open intervals starting at x, of lengths 1, one half, one quarter and one eighth, stacked above "
       "the line, each with a solid left end and a hollow right end.")


@figure("g1-metz-opening", size=(FULL, 2.0), panels=2, share=False, ratios=(1, 1.1), alt=ALT)
def opening(a, b):
    a.region(U, color="accent", k=0.88, edge="ink")
    a.label((1.9, 1.05), "U", pos="above right", size="footnotesize")
    for n in range(5):
        a.circle((0, 0), R0 / 2 ** n, color="muted" if n == 0 else "accent", width=0.7,
                 dash="dashed" if n == 0 else "solid")
    a.point((0, 0), r=1.4)
    a.label((0.0, -0.3), "x", pos="center", size="footnotesize", halo=True)
    a.label((R0 * 0.71, -R0 * 0.71), "B(x, 1)", pos="below right", size="scriptsize")
    a.view(-2.6, 2.6, -1.8, 1.8)
    b.segment((-0.4, 0), (2.4, 0), color="ink", width=0.6)
    b.point((0, 0), r=1.4)
    b.label((0, 0), "x", pos="below", size="footnotesize")
    for n in range(4):
        y = 0.3 + 0.3 * n
        L = 2.0 / 2 ** n
        b.segment((0, y), (L, y), color="accent", width=1.2)
        b.point((0, y), r=1.3, color="accent")
        b.point((L, y), r=1.3, color="accent", hollow=True)
        b.label((L, y), f"x + 2^{{-{n}}}", pos="right", size="scriptsize")
    b.text((1.0, -0.38), "Sorgenfrey line", pos="center", size="scriptsize")
    b.view(-0.5, 3.1, -0.6, 1.4)
