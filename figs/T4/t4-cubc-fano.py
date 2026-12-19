"""T4, Chapter 1, fig:cubc-fano. The projective plane over the field with two elements.

The seven points of P^2(F_2) sit at the corners, the midpoints of the sides and the centre of a triangle. The program
checks that each of the seven lines aX + bY + cZ = 0 holds exactly the three points drawn on it, that the sides and
medians are six lines and that the inscribed circle carries the seventh, X + Y + Z = 0.
"""

import itertools
import math

from mhb.figlib import HALF, figure

PTS = [v for v in itertools.product(range(2), repeat=3) if any(v)]
assert len(PTS) == 7
H = math.sqrt(3) / 2
POS = {(1, 0, 0): (-1.0, 0.0), (0, 1, 0): (1.0, 0.0), (0, 0, 1): (0.0, 2 * H)}
POS[(1, 1, 0)] = (0.0, 0.0)
POS[(0, 1, 1)] = (0.5, H)
POS[(1, 0, 1)] = (-0.5, H)
POS[(1, 1, 1)] = (0.0, 2 * H / 3)


def on(line, p):
    return sum(a * b for a, b in zip(line, p)) % 2 == 0


LINES = {ln: [p for p in PTS if on(ln, p)] for ln in PTS}
assert all(len(v) == 3 for v in LINES.values())
CIRCLE = (1, 1, 1)
assert sorted(LINES[CIRCLE]) == sorted([(1, 1, 0), (0, 1, 1), (1, 0, 1)])
# every other line is straight in the picture: its three points are collinear in the plane
for ln, ps in LINES.items():
    if ln != CIRCLE:
        (a, b), (c, d), (e, f) = (POS[p] for p in ps)
        assert abs((c - a) * (f - b) - (d - b) * (e - a)) < 1e-9
R = 2 * H / 3
assert all(abs(math.dist(POS[(1, 1, 1)], POS[p]) - R) < 1e-9 for p in LINES[CIRCLE])
assert sorted(LINES[(0, 0, 1)]) == sorted([(1, 0, 0), (0, 1, 0), (1, 1, 0)])

ALT = ("A triangle with its three medians and its inscribed circle, which make seven lines through seven points. "
       "The corners are [1:0:0] at the lower left, [0:1:0] at the lower right and [0:0:1] at the top. The midpoints "
       "of the sides are [1:1:0] at the bottom, [0:1:1] at the right and [1:0:1] at the left, and the centre is "
       "[1:1:1]. The bottom side, the line at infinity Z = 0, is drawn in the accent colour.")

LAB = {(1, 0, 0): "below left", (0, 1, 0): "below right", (0, 0, 1): "above", (1, 1, 0): "below",
       (0, 1, 1): "right", (1, 0, 1): "left", (1, 1, 1): 60}


def name(p):
    return "[" + " : ".join(str(v) for v in p) + "]"


@figure("t4-cubc-fano", size=(HALF + 0.6, 2.6), alt=ALT)
def plot(c):
    for ln, ps in LINES.items():
        if ln == CIRCLE:
            continue
        xy = sorted(POS[p] for p in ps)
        col, w = ("accent", 1.1) if ln == (0, 0, 1) else ("ink", 0.7)
        c.segment(xy[0], xy[-1], color=col, width=w)
    c.circle(POS[(1, 1, 1)], R, color="ink", width=0.7)
    for p in PTS:
        c.point(POS[p], color="ink")
        c.label(POS[p], name(p), pos=LAB[p], size="footnotesize", gap=3.3, halo=p == (1, 1, 1))
    c.view(-1.5, 1.5, -0.35, 2 * H + 0.3)
