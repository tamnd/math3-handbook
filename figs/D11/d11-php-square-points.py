"""D11, Chapter 5, fig:php-square-points. Fifty-one points in a unit square, three of them in a disc of radius 1/7.

The square is cut into 25 small squares of side 1/5. The method: the program places 51 points at random (seed 51),
counts the points of each small square, checks that some small square holds at least three, and checks that the
disc of radius 1/7 about the centre of that small square holds all of the small square: its half diagonal is
sqrt(2)/10 = 0.1414, less than 1/7 = 0.1429.
"""

import math
import random

from mhb.figlib import FULL, figure, tint

R = random.Random(51)
PTS = [(R.random(), R.random()) for _ in range(51)]
CELL = {}
for p in PTS:
    CELL.setdefault((min(int(p[0] * 5), 4), min(int(p[1] * 5), 4)), []).append(p)
FULLEST = max(CELL, key=lambda k: len(CELL[k]))
assert len(CELL[FULLEST]) >= 3 and len(PTS) == 2 * 25 + 1
CTR = ((FULLEST[0] + 0.5) / 5, (FULLEST[1] + 0.5) / 5)
assert math.sqrt(2) / 10 < 1 / 7
assert all(math.dist(p, CTR) <= math.sqrt(2) / 10 for p in CELL[FULLEST])

S = 2.3
ALT = ("A square cut into a five by five grid of small squares, with 51 dots scattered over it. One small square "
       "is shaded; it holds at least three dots. A circle of radius one seventh around its centre passes just "
       "outside the corners of the shaded square.")


@figure("d11-php-square-points", size=(FULL, 2.5), alt=ALT)
def square_points(c):
    i, j = FULLEST
    c.polygon([(i * S / 5, j * S / 5), ((i + 1) * S / 5, j * S / 5), ((i + 1) * S / 5, (j + 1) * S / 5),
               (i * S / 5, (j + 1) * S / 5)], color="ink", width=0.5, fill=tint("accent", 0.7))
    for k in range(1, 5):
        c.segment((k * S / 5, 0), (k * S / 5, S), color=tint("ink", 0.55), width=0.4)
        c.segment((0, k * S / 5), (S, k * S / 5), color=tint("ink", 0.55), width=0.4)
    c.polygon([(0, 0), (S, 0), (S, S), (0, S)], color="ink", width=0.9)
    c.circle((CTR[0] * S, CTR[1] * S), S / 7, color="accent", width=1.0)
    for p in PTS:
        hot = p in CELL[FULLEST]
        c.point((p[0] * S, p[1] * S), r=2.0 if hot else 1.5, color="accent" if hot else "ink")
    c.label((0, 0), "0", pos="below left", size="scriptsize")
    c.label((S, 0), "1", pos="below", size="scriptsize")
    c.label((0, S), "1", pos="left", size="scriptsize")
