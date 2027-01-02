"""G25, Chapter 7, fig:shlt-doily. The polar space of the alternating form on F_2^4, drawn with pairs.

The points are the 15 pairs ab of {1, ..., 6}, and the lines are the 15 splittings of {1, ..., 6} into three pairs.
The drawing is invariant under the rotation i -> i + 1 of {1, ..., 5}, which fixes 6. The pairs i6 are the midpoints of
the sides of a pentagon, the pairs {j, j + 2} are its vertices, and the pairs {j, j + 1} lie inside. Each line is a
segment or a circular arc through its three points. The program checks the incidences.
"""

from itertools import combinations
import math

from mhb.figlib import FULL, figure

SIX = range(1, 7)
PAIRS = [frozenset(p) for p in combinations(SIX, 2)]
LINES = set()
for p in PAIRS:
    for q in PAIRS:
        if not p & q:
            LINES.add(frozenset([p, q, frozenset(set(SIX) - p - q)]))
assert len(PAIRS) == 15 and len(LINES) == 15
for p in PAIRS:
    assert sum(1 for L in LINES if p in L) == 3
for p, q in combinations(PAIRS, 2):
    assert sum(1 for L in LINES if p in L and q in L) == (0 if p & q else 1)

R_MID = math.cos(math.pi / 5)   # the midpoints of the sides
R_IN = 0.45                     # the inner points
# The turn of the inner points, in units of 72 degrees. It puts the midpoint of a side and two inner points on a
# straight line, so that these five lines form a pentagram; the other five lines are arcs.
D_IN = 2.5 - math.degrees(math.acos(R_IN * math.cos(2 * math.pi / 5) / R_MID)) / 72


def polar(r, k):
    t = math.pi / 2 + 2 * math.pi * k / 5
    return (r * math.cos(t), r * math.sin(t))


def res(i):
    """The residue of i in {1, ..., 5}."""
    return (i - 1) % 5 + 1


POS = {}
for i in range(1, 6):
    POS[frozenset([i, 6])] = polar(R_MID, i)
    POS[frozenset([i, res(i + 2)])] = polar(1.0, i + 3.5)
    POS[frozenset([i, res(i + 1)])] = polar(R_IN, i + 0.5 + D_IN)
assert len(POS) == 15


def name(p):
    return "".join(str(k) for k in sorted(p))


def circumcentre(p, q, r):
    ax, ay = p
    bx, by = q
    cx, cy = r
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    if abs(d) < 1e-9:
        return None
    ux = ((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay) + (cx * cx + cy * cy) * (ay - by)) / d
    uy = ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx) + (cx * cx + cy * cy) * (bx - ax)) / d
    return (ux, uy)


def arc_points(p, m, q, n=60):
    """Points of the circular arc from p through m to q."""
    c = circumcentre(p, m, q)
    if c is None:
        return [p, q]
    r = math.dist(c, p)
    a0, am, a1 = (math.atan2(v[1] - c[1], v[0] - c[0]) for v in (p, m, q))
    two = 2 * math.pi
    # go from a0 to a1 in the direction that passes am
    d1 = (a1 - a0) % two
    dm = (am - a0) % two
    if dm > d1:
        d1 -= two
    return [(c[0] + r * math.cos(a0 + d1 * k / n), c[1] + r * math.sin(a0 + d1 * k / n)) for k in range(n + 1)]


def middle(line):
    """The order (end, middle, end) of the three points of a line: the middle point is the one with the
    smallest sum of distances to the other two."""
    pts = list(line)
    m = min(pts, key=lambda v: sum(math.dist(POS[v], POS[w]) for w in pts))
    e = [v for v in pts if v != m]
    return e[0], m, e[1]


STRAIGHT = [L for L in LINES if circumcentre(*(POS[v] for v in middle(L))) is None]
assert len(STRAIGHT) == 10

ALT = ("Fifteen points labelled by the pairs 12, 13, ..., 56. Five pairs with the number 6 are the midpoints of the "
       "sides of a pentagon, five pairs are its vertices, and five pairs lie inside. The five sides of the pentagon and the five "
       "lines of a star inside it are straight, and five more lines are arcs. Each line joins three pairs that "
       "split the numbers 1 to 6.")


@figure("g25-shlt-doily", size=(FULL * 0.62, 3.2), alt=ALT)
def plot(a):
    for line in sorted(LINES, key=lambda L: sorted(name(p) for p in L)):
        p, m, q = middle(line)
        color = "accent" if circumcentre(POS[p], POS[m], POS[q]) is not None else "ink"
        a.polyline(arc_points(POS[p], POS[m], POS[q]), color=color, width=0.9)
    for p in PAIRS:
        x, y = POS[p]
        a.point(POS[p], name(p), pos=math.degrees(math.atan2(y, x)) + (0 if math.hypot(x, y) > 0.6 else -39), r=1.8)
