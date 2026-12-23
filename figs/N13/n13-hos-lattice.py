"""N13, Chapter 10, fig:hos-lattice. The 317 integer points in the disc of radius 10.

The program checks the count 317 and the area 314.16.
"""

import math

from mhb.figlib import FULL, figure

R = 10
POINTS = [(x, y) for x in range(-R, R + 1) for y in range(-R, R + 1)]
INSIDE = [p for p in POINTS if p[0] ** 2 + p[1] ** 2 <= R * R]
assert len(INSIDE) == 317 and f"{math.pi * R * R:.2f}" == "314.16"

ALT = ("A circle with the radius 10 on a square grid of points. The 317 points inside the circle and on it are dark, and the points "
       "outside are pale.")


@figure("n13-hos-lattice", size=(FULL * 0.5, 2.6), alt=ALT)
def lattice(c):
    c.view(-10.6, 10.6, -10.6, 10.6)
    c.circle((0, 0), R, color="accent", width=1.1)
    for p in POINTS:
        if p in INSIDE:
            c.point(p, r=0.9)
        else:
            c.point(p, color="light", r=0.9)
