"""N7, Chapter 4, fig:hahn-not-convex. Disjoint sets that are not convex and that no line separates.

Left: the closed ring 0.75 <= |p| <= 1.2 and the closed disc |p| <= 0.35 inside its hole. Right: two combs, each a bar
with teeth, whose teeth interleave without touching. In each panel a point of one set lies inside the convex hull of
the other, so no line leaves the two sets on its two sides. The program checks that the sets are disjoint on a fine
grid, and that these points lie in the hulls.
"""

from mhb.figlib import FULL, figure
import math

LOWER = [(-1.2, -1), (1.2, -1), (1.2, 0.6), (0.8, 0.6), (0.8, -0.7), (0.2, -0.7), (0.2, 0.6), (-0.2, 0.6),
         (-0.2, -0.7), (-0.8, -0.7), (-0.8, 0.6), (-1.2, 0.6)]
UPPER = [(-1.2, 1.1), (1.2, 1.1), (1.2, 0.8), (0.6, 0.8), (0.6, -0.4), (0.4, -0.4), (0.4, 0.8), (-0.4, 0.8),
         (-0.4, -0.4), (-0.6, -0.4), (-0.6, 0.8), (-1.2, 0.8)]


def inside(poly, p):
    """Ray casting; points on an edge count as inside."""
    x, y = p
    hit = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if min(x1, x2) - 1e-12 <= x <= max(x1, x2) + 1e-12 and min(y1, y2) - 1e-12 <= y <= max(y1, y2) + 1e-12:
            if abs((x2 - x1) * (y - y1) - (y2 - y1) * (x - x1)) < 1e-12:
                return True
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
            hit = not hit
    return hit


GRID = [(i / 100, j / 100) for i in range(-130, 131) for j in range(-130, 131)]
assert not any(inside(LOWER, p) and inside(UPPER, p) for p in GRID)
assert not any(0.75 <= math.hypot(*p) <= 1.2 and math.hypot(*p) <= 0.35 for p in GRID)
assert inside([(-1.2, -1), (1.2, -1), (1.2, 0.6), (-1.2, 0.6)], (0.5, 0.0)) and inside(UPPER, (0.5, 0.0))
assert inside([(-1.2, -0.4), (1.2, -0.4), (1.2, 1.1), (-1.2, 1.1)], (0.0, 0.5)) and inside(LOWER, (0.0, 0.5))
# the hull of the ring is the disc of radius 1.2, which contains the small disc

ALT = ("Two panels. Left: a shaded ring and a small shaded disc in its hole. Right: two combs; the lower one has a bar "
       "at the bottom with three teeth pointing up, the upper one has a bar at the top with two teeth pointing down, "
       "and the teeth sit between each other without touching. No straight line has one set on each side.")


def ring(n=144, r0=0.75, r1=1.2):
    outer = [(r1 * math.cos(2 * math.pi * k / n), r1 * math.sin(2 * math.pi * k / n)) for k in range(n + 1)]
    inner = [(r0 * math.cos(-2 * math.pi * k / n), r0 * math.sin(-2 * math.pi * k / n)) for k in range(n + 1)]
    return outer, inner


@figure("n7-hahn-not-convex", size=(FULL, 2.1), panels=2, share=True, aspect="equal", alt=ALT)
def not_convex(left, right):
    for c in (left, right):
        c.view(-1.4, 1.4, -1.3, 1.3)
    outer, inner = ring()
    left.region(outer + inner, color="series1", k=0.8)
    left.path(outer, color="series1", width=0.9)
    left.path(inner, color="series1", width=0.9)
    left.circle((0, 0), 0.35, color="series2", width=0.9, fill="series2!20")
    left.caption = "a ring and a disc"
    right.region(LOWER, color="series1", k=0.8, edge="series1", width=0.9)
    right.region(UPPER, color="series2", k=0.8, edge="series2", width=0.9)
    right.caption = "two combs"
