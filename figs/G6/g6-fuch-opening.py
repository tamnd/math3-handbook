"""G6, Chapter 10, fig:fuch-opening. The tiling of the disc by regular octagons with the angles pi/4.

The octagon has its centre at 0, and the others come from it by reflections in the sides. Octagons with a Euclidean diameter
under 0.035 are left out. The program checks the angles, that eight octagons meet at a corner of the middle one, and that all sides
have the same hyperbolic length.
"""

import math

from mhb.figlib import FULL, figure

from fuchkit import angle, dist, edges, geo, key, outline, regular, tiling, xy

P = regular(8, math.pi / 4)
assert all(abs(angle(P, k) - math.pi / 4) < 1e-9 for k in range(8))
TILES = [v for v, _ in tiling(P, 0.035)]
SIDES = edges(TILES)
assert all(sum(key(p) in {key(z) for z in v} for v in TILES) == 8 for p in P)
assert max(abs(dist(p, q) - dist(P[0], P[1])) for p, q in SIDES) < 1e-3

ALT = ("The unit disc filled with octagons whose sides are circular arcs. The large octagon in the middle is shaded. Eight "
       "octagons meet at each of its corners, and towards the circle the octagons look smaller and smaller.")


@figure("g6-fuch-opening", size=(FULL * 0.62, 3.2), alt=ALT)
def plot(c):
    c.region(xy(outline(P)), color="accent", k=0.72)
    for p, q in SIDES:
        c.path(xy(geo(p, q)), color="ink", width=0.7 if abs(p) < 0.9 and abs(q) < 0.9 else 0.35)
    c.path(xy(outline(P)), color="accent", width=1.4, closed=True)
    c.circle((0, 0), 1, color="ink", width=1.0)
