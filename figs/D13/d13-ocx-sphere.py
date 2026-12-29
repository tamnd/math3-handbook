"""D13, Chapter 7, fig:ocx-sphere. The order complex of the proper part of B_4, drawn flat: the corners 1, 2, 3 of a
large triangle, the point 4 at its centre, and each face 124, 134, 234 cut into six small triangles. Checked: the 14
proper nonempty subsets of {1, 2, 3, 4}; the 36 pairs and 24 chains of three sets; the drawn segments are the 30
pairs whose larger set is not 123 and the drawn triangles are the 18 chains whose top is not 123; each drawn point
is the mean of the corners of its set; reduced Euler characteristic -1 + 14 - 36 + 24 = 1 = mu(B_4)."""

import math
from itertools import combinations

from mhb.figlib import figure

SETS = [frozenset(c) for k in (1, 2, 3) for c in combinations((1, 2, 3, 4), k)]
PAIRS = [(a, b) for a in SETS for b in SETS if a < b]
CHAINS = [(a, b, d) for a, b in PAIRS for d in SETS if b < d]
assert (len(SETS), len(PAIRS), len(CHAINS)) == (14, 36, 24)
assert -1 + len(SETS) - len(PAIRS) + len(CHAINS) == 1 == (-1) ** 4
TOP = frozenset((1, 2, 3))
SHOWN = [s for s in SETS if s != TOP]
SEGS = [(a, b) for a, b in PAIRS if b != TOP]
TRIS = [t for t in CHAINS if t[2] != TOP]
assert (len(SEGS), len(TRIS)) == (30, 18)

H = math.sqrt(3)
CORNER = {1: (-2.0, -2 * H / 3), 2: (2.0, -2 * H / 3), 3: (0.0, 4 * H / 3), 4: (0.0, 0.0)}
AT = {s: (sum(CORNER[v][0] for v in s) / len(s), sum(CORNER[v][1] for v in s) / len(s)) for s in SHOWN}
assert AT[frozenset((4,))] == (0.0, 0.0)


def name(s):
    return "".join(map(str, sorted(s)))


def label_place(s, d):
    """The label of s, at distance d from its point, in the middle of one of the widest gaps between the segments
    at the point: the gap that puts the label farthest from the other points."""
    x, y = AT[s]
    nbrs = [b if a == s else a for a, b in SEGS if s in (a, b)]
    angs = sorted(math.atan2(AT[t][1] - y, AT[t][0] - x) % (2 * math.pi) for t in nbrs)
    gaps = [((angs[(i + 1) % len(angs)] - angs[i]) % (2 * math.pi) or 2 * math.pi, angs[i]) for i in range(len(angs))]
    widest = max(g for g, _ in gaps)
    best = []
    for g, a in gaps:
        if g > widest - 1e-6:
            q = (x + d * math.cos(a + g / 2), y + d * math.sin(a + g / 2))
            best.append((min(math.dist(AT[t], q) for t in SHOWN if t != s), q, g))
    return max(best)


DIST = 0.2
ALT = ("A large triangle with the corners 1, 2 and 3 and the point 4 at its centre; segments join 4 to the three "
       "corners. The midpoints 12, 13, 23 of the sides and 14, 24, 34 of the segments from the centre are marked, and "
       "the points 124, 134, 234 at the centres of the three inner triangles. Each inner triangle is cut into six "
       "small triangles by the segments from its centre to its corners and to the midpoints of its sides. So 18 "
       "small triangles are drawn. The region outside the large triangle stands for the face 123.")


@figure("d13-ocx-sphere", size=(4.2, 3.6), aspect="equal", alt=ALT)
def draw(c):
    for a, b in SEGS:
        edge = len(a) == 1 and len(b) == 2
        c.segment(AT[a], AT[b], width=0.8 if edge else 0.4, color="ink" if edge else "muted")
    for s in SHOWN:
        d = DIST if len(s) < 3 else DIST * 1.25
        other, q, gap = label_place(s, d)
        assert gap > math.radians(55) and other > 2 * d, (name(s), math.degrees(gap), other)
        c.point(AT[s], r=1.8, color="accent" if len(s) == 1 else "ink")
        c.label(q, name(s), pos="center", size="scriptsize")
