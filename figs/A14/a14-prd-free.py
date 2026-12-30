"""A14, Chapter 4, fig:prd-free. The cube 2^3 with the order of the coordinates, as the dual space of the free
bounded distributive lattice on r, s, t, with the up-set e(r) and e(s) = {110, 111} in color. Checked by the asserts:
the lines are the 12 covers, which change one coordinate from 0 to 1; no line passes near a point other than its
ends; the colored set is the set of the points with x(r) = x(s) = 1, and it is an up-set."""

import itertools
import math

from mhb.figlib import figure

PTS = ["".join(t) for t in itertools.product("01", repeat=3)]
STEP = [(-1.0, 1.0), (0.0, 1.0), (1.0, 1.0)]
AT = {p: (sum(STEP[i][0] for i in range(3) if p[i] == "1"), sum(STEP[i][1] for i in range(3) if p[i] == "1"))
      for p in PTS}
assert len(set(AT.values())) == 8
COV = [(a, b) for a in PTS for b in PTS if sum(x != y for x, y in zip(a, b)) == 1 and a < b]
assert len(COV) == 12
MARK = {p for p in PTS if p[0] == "1" and p[1] == "1"}
assert MARK == {"110", "111"}
assert all(b in MARK for a in MARK for b in PTS if all(x <= y for x, y in zip(a, b)))


def dist(p, a, b):
    (px, py), (ax, ay), (bx, by) = p, a, b
    t = max(0.0, min(1.0, ((px - ax) * (bx - ax) + (py - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2)))
    return math.hypot(px - ax - t * (bx - ax), py - ay - t * (by - ay))


assert all(dist(AT[d], AT[a], AT[b]) > 0.3 for a, b in COV for d in PTS if d not in (a, b))

ALT = ("A cube drawn as an ordered set in four rows: 000 at the bottom; 100, 010, 001; 110, 101, 011; 111 at the "
       "top. Lines join points that differ in one place. The points 110 and 111 and the line between them are in "
       "color.")


@figure("a14-prd-free", size=(2.6, 2.4), alt=ALT)
def free(c):
    for a, b in COV:
        c.segment(AT[a], AT[b], color="accent" if a in MARK and b in MARK else "ink", width=0.6)
    for p in PTS:
        side = "left" if AT[p][0] < 0 else "right"
        c.point(AT[p], p, pos=side, r=1.9, color="accent" if p in MARK else "ink", size="scriptsize", halo=True)
