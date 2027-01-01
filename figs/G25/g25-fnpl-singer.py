"""G25, Chapter 5, fig:fnpl-singer. The planar difference set {0, 1, 3, 9} modulo 13.

The residues are on a circle. The six chords join the four points of the set. The program checks that the lengths
of the chords, measured in steps around the circle, are 1, 2, 3, 4, 5 and 6, each once.
"""

import math
from itertools import combinations

from mhb.figlib import FULL, figure

V, D = 13, (0, 1, 3, 9)
LENGTHS = sorted(min((x - y) % V, (y - x) % V) for x, y in combinations(D, 2))
assert LENGTHS == [1, 2, 3, 4, 5, 6]

ALT = ("Thirteen points on a circle with the numbers 0 to 12 in clockwise order, 0 at the top. The points 0, 1, 3 "
       "and 9 are filled, and the six chords between them are drawn. The others are hollow.")


def place(k):
    t = math.pi / 2 - 2 * math.pi * k / V
    return (math.cos(t), math.sin(t))


@figure("g25-fnpl-singer", size=(FULL * 0.55, 2.7), alt=ALT)
def plot(a):
    a.circle((0, 0), 1.0, color="light", width=0.5)
    for x, y in combinations(D, 2):
        a.segment(place(x), place(y), color="accent", width=1.0)
    for k in range(V):
        a.point(place(k), str(k), pos=90 - 360 * k / V, hollow=k not in D, r=2.3, size="footnotesize",
                color="accent" if k in D else "ink")
