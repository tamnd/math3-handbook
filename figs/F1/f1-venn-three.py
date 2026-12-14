"""F1, Chapter 4, fig:venn-three. Three sets A, B, C in a universe U cut the frame into eight regions.

Region k is the set of points with one pattern of membership: 1 in A only, 2 in B only, 3 in C only, 4 in A and B
but not C, 5 in A and C but not B, 6 in B and C but not A, 7 in all three, 8 in none. The method: the program finds
a point far inside each region (region_center of _f1.py) and checks that every one of the eight patterns occurs, so
that the picture shows all eight regions.
"""

import itertools
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _f1 import inside, outlines, region_center  # noqa: E402

from mhb.figlib import figure  # noqa: E402

R = 1.0
CIRCLES = [((0.0, 0.0), R), ((1.1, 0.0), R), ((0.55, -0.95), R)]
BOX = (-1.3, 2.4, -2.2, 1.25)
NUMBER = {(1, 0, 0): 1, (0, 1, 0): 2, (0, 0, 1): 3, (1, 1, 0): 4, (1, 0, 1): 5, (0, 1, 1): 6, (1, 1, 1): 7}
assert len(NUMBER) == 7 and sorted(NUMBER.values()) == list(range(1, 8))
PLACES = {}
for pat in itertools.product((1, 0), repeat=3):
    if any(pat):
        PLACES[NUMBER[pat]] = region_center(CIRCLES, tuple(map(bool, pat)), BOX)
PLACES[8] = (2.15, -1.95)
assert not any(inside(c, PLACES[8]) for c in CIRCLES)
assert all(math.hypot(PLACES[8][0] - c[0][0], PLACES[8][1] - c[0][1]) > R + 0.3 for c in CIRCLES)

ALT = ("Three overlapping circles A, B and C inside a frame U. The eight regions carry the numbers 1 to 8: 1, 2, 3 in "
       "one circle only; 4, 5, 6 in two circles; 7 in the middle, in all three; 8 outside all three.")


@figure("f1-venn-three", size=(2.6, 2.3), alt=ALT)
def venn_three(c):
    c.region(list(c.P(p) for p in [(BOX[0], BOX[2]), (BOX[1], BOX[2]), (BOX[1], BOX[3]), (BOX[0], BOX[3])]),
             color="accent", k=0.95)
    from _f1 import shade
    shade(c, CIRCLES, (True, True, True), k=0.75)
    outlines(c, CIRCLES, BOX, names=("A", "B", "C", "U"),
             name_at=((-0.85, 0.85), (1.95, 0.85), (1.5, -1.85), (-1.1, -2.03)))
    for k, p in PLACES.items():
        c.label(p, str(k), pos="center")
