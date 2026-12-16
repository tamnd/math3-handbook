"""G1, Chapter 8, fig:fil-ultrafilter. An ultrafilter on the square takes one side of each split.

Three splits of [0, 1]^2 in two parts, and the part that an ultrafilter U takes in each, in colour: (a) the left
half x < 1/2; (b) the outside of the disc with centre (1/2, 0.6) and radius 0.3; (c) the part below the line
y = 0.75 - 0.2x. (d) The intersection of the three sets, which is in U and so is not empty. The program finds the
point where the line meets the circle, builds the boundary of the intersection (the bottom edge, a piece of the
line x = 1/2, an arc of the circle and a piece of the line), and checks on a grid of points, away from the
boundaries, that a point lies inside this polygon exactly when it lies in all three sets.
"""

import math

from mhb.figlib import FULL, figure

CX, CY, CR = 0.5, 0.6, 0.3


def line(x):
    return 0.75 - 0.2 * x


def on_circle(t):
    return (CX + CR * math.cos(t), CY + CR * math.sin(t))


def gap(t):
    x, y = on_circle(t)
    return y - line(x)


lo, hi = math.pi / 2, math.pi                     # gap > 0 at lo, gap < 0 at hi
assert gap(lo) > 0 > gap(hi)
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if gap(mid) > 0 else (lo, mid)
TS = hi


def arc(a0, a1, n=60):
    return [on_circle(a0 + (a1 - a0) * k / n) for k in range(n + 1)]


INTER = [(0, 0), (0.5, 0)] + arc(3 * math.pi / 2, TS) + [(0, line(0))]


def in_a(p):
    return p[0] < 0.5


def in_b(p):
    return math.hypot(p[0] - CX, p[1] - CY) > CR


def in_c(p):
    return p[1] < line(p[0])


def in_poly(poly, p):
    inside = False
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % len(poly)]
        if (y1 > p[1]) != (y2 > p[1]) and p[0] < x1 + (p[1] - y1) * (x2 - x1) / (y2 - y1):
            inside = not inside
    return inside


for i in range(1, 100):
    for j in range(1, 100):
        p = (i / 100 + 0.003, j / 100 + 0.003)
        near = (abs(p[0] - 0.5) < 0.01 or abs(math.hypot(p[0] - CX, p[1] - CY) - CR) < 0.01
                or abs(p[1] - line(p[0])) < 0.01)
        if not near:
            assert in_poly(INTER, p) == (in_a(p) and in_b(p) and in_c(p)), p
SQ = [(0, 0), (1, 0), (1, 1), (0, 1)]
DISC = arc(0, 2 * math.pi, 120)[:-1]
ALT = ("Four unit squares. (a) The left half is coloured. (b) A disc in the upper middle is white and the rest of "
       "the square is coloured. (c) A slanted line splits the square; the lower part is coloured. (d) The part that "
       "is coloured in all three: the lower left part of the square, below the line and outside the disc, with a "
       "curved notch where the disc was.")


@figure("g1-fil-ultrafilter", size=(FULL, 1.5), panels=4, alt=ALT)
def ultra(a, b, c, d):
    for cv in (a, b, c, d):
        cv.view(-0.05, 1.05, -0.05, 1.05)
    a.region([(0, 0), (0.5, 0), (0.5, 1), (0, 1)], color="accent", k=0.72)
    a.segment((0.5, 0), (0.5, 1), color="accent", width=0.8)
    b.region(SQ, color="accent", k=0.72)
    b.region(DISC, color="accent", k=1.0, edge="accent")
    c.region([(0, 0), (1, 0), (1, line(1)), (0, line(0))], color="accent", k=0.72)
    c.segment((0, line(0)), (1, line(1)), color="accent", width=0.8)
    d.region(INTER, color="accent", k=0.6, edge="accent")
    d.segment((0.5, 0), (0.5, 1), color="muted", width=0.4, dash="dashed")
    d.circle((CX, CY), CR, color="muted", width=0.4, dash="dashed")
    d.segment((0, line(0)), (1, line(1)), color="muted", width=0.4, dash="dashed")
    for cv in (a, b, c, d):
        cv.polygon(SQ, color="ink", width=0.6)
