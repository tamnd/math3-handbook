"""N5, Chapter 10, fig:rmt-exhaustion.

The compact sets K_n = {|z| <= n, dist(z, C \\ U) >= 1/n} for the slit plane U = C minus (-infinity, 0], drawn for
n = 2, 3, 5. The distance from z to the ray is |z| when Re z >= 0 and |Im z| when Re z < 0, so K_n is the closed disc
of radius n minus the strip |Im z| < 1/n on the left and minus the disc of radius 1/n about 0. Each K_n lies inside
the next one, and together they fill U.

The method: the program builds the boundary of each K_n as a polygon and checks on a grid that the points inside the
polygon are the points with |z| <= n and distance at least 1/n from the ray.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def dist_ray(x, y):
    return math.hypot(x, y) if x >= 0 else abs(y)


def boundary(n):
    e = 1 / n
    a = math.asin(e / n)
    outer = [(n * math.cos(t), n * math.sin(t)) for t in np.linspace(math.pi - a, -math.pi + a, 240)]
    inner = [(e * math.cos(t), e * math.sin(t)) for t in np.linspace(-math.pi / 2, math.pi / 2, 60)]
    return outer + [(0, -e)] + inner + [(0, e)]


def inside(poly, x, y):
    s = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
            s = not s
    return s


NS = [2, 3, 5]
for n in NS:
    P = boundary(n)
    for x in np.linspace(-5.3, 5.3, 41):
        for y in np.linspace(-5.3, 5.3, 41):
            want = math.hypot(x, y) <= n and dist_ray(x, y) >= 1 / n
            if abs(math.hypot(x, y) - n) > 0.05 and abs(dist_ray(x, y) - 1 / n) > 0.05:
                assert inside(P, x, y) == want
ALT = ("One panel. The plane with a thick ray along the negative real axis. Three nested shaded discs about the "
       "origin, of radii 2, 3 and 5. Each one has a thin channel cut out along the ray and a small round hole "
       "at the origin; the channels and holes get narrower as the discs grow.")


@figure("n5-rmt-exhaustion", size=(FULL * 0.5, 2.6), alt=ALT)
def exhaustion(c):
    c.view(-5.6, 5.6, -5.6, 5.6)
    for n, col in zip(reversed(NS), ["series3", "series2", "series1"]):
        c.region(boundary(n), color=col, k=0.6, edge="ink")
    c.segment((-5.5, 0), (0, 0), color="ink", width=1.2)
    for n in NS:
        c.label((n * math.cos(0.75), n * math.sin(0.75)), f"K_{n}", pos="above right", size="scriptsize")
