"""G2, Chapter 8, fig:rpp-fano. The Fano plane as P^2(F_2).

The seven points of P^2(F_2) are the nonzero vectors of F_2^3. The drawing is that of fig:hax-fano in Chapter 1: the
corners are 100, 010, 001, the midpoints are the sums of two corners and the centre is 111. Three points are on a line
exactly when their sum is 0. The program checks that the seven lines of the drawing are these triples.
"""

import math
from itertools import combinations

from mhb.figlib import figure

POS = {1: (0.0, 0.0), 2: (2.0, 0.0), 3: (1.0, math.sqrt(3))}
POS[4] = tuple((POS[2][i] + POS[3][i]) / 2 for i in range(2))
POS[5] = tuple((POS[1][i] + POS[3][i]) / 2 for i in range(2))
POS[6] = tuple((POS[1][i] + POS[2][i]) / 2 for i in range(2))
POS[0] = (1.0, math.sqrt(3) / 3)
V = {1: (1, 0, 0), 2: (0, 1, 0), 3: (0, 0, 1), 4: (0, 1, 1), 5: (1, 0, 1), 6: (1, 1, 0), 0: (1, 1, 1)}
LINES = [{0, 1, 4}, {0, 2, 5}, {0, 3, 6}, {1, 2, 6}, {2, 3, 4}, {1, 3, 5}, {4, 5, 6}]
triples = [set(t) for t in combinations(V, 3) if all(sum(V[k][i] for k in t) % 2 == 0 for i in range(3))]
assert sorted(map(sorted, triples)) == sorted(map(sorted, LINES))
R = math.dist(POS[0], POS[4])

ALT = ("The Fano plane drawn as a triangle with its three medians and its inscribed circle. Each of the seven "
       "points carries a string of three binary digits: the corners 100, 010 and 001, the midpoints 011, 101 and "
       "110, and the centre 111.")

LP = {0: "right", 1: "below left", 2: "below right", 3: "above", 4: "above right", 5: "above left",
      6: "below"}


@figure("g2-rpp-fano", size=(2.6, 2.3), alt=ALT)
def fano(c):
    c.circle(POS[0], R, color="series2", width=1.0)
    for a, b in ((1, 2), (2, 3), (1, 3), (1, 4), (2, 5), (3, 6)):
        c.segment(POS[a], POS[b], color="series1")
    for k, p in POS.items():
        c.point(p, "".join(map(str, V[k])), pos=LP[k], halo=V[k] == (1, 1, 1))
