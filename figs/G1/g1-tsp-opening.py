"""G1, Chapter 1, fig:tsp-opening. The nine topologies on three points, up to homeomorphism.

The method: the program lists all families of subsets of {0, 1, 2} that contain the empty set and the whole set and are
closed under union and intersection, and checks that there are 29 of them. It sorts them into classes under the six
permutations of the points and checks that there are nine classes whose sizes add up to 29. Each panel draws one member
of a class: the three points sit at the corners of a triangle, each open set other than the empty set and the whole set
is a rounded hull around its points, with a radius that grows with the size of the set, and the whole set is the grey
hull. The number under a panel is the number of topologies in the class.
"""

import itertools
import math

from mhb.figlib import FULL, figure, tint

PTS = range(3)
SUBSETS = [frozenset(s) for k in range(4) for s in itertools.combinations(PTS, k)]
FULLSET = frozenset(PTS)


def is_topology(fam):
    return (frozenset() in fam and FULLSET in fam
            and all(a | b in fam and a & b in fam for a in fam for b in fam))


INNER = [s for s in SUBSETS if s and s != FULLSET]
TOPS = []
for k in range(len(INNER) + 1):
    for extra in itertools.combinations(INNER, k):
        fam = frozenset(extra) | {frozenset(), FULLSET}
        if is_topology(fam):
            TOPS.append(fam)
assert len(TOPS) == 29


def image(fam, p):
    return frozenset(frozenset(p[x] for x in s) for s in fam)


CLASSES = {}
for t in TOPS:
    key = min(tuple(sorted(tuple(sorted(s)) for s in image(t, p))) for p in itertools.permutations(PTS))
    CLASSES.setdefault(key, []).append(t)
assert len(CLASSES) == 9 and sum(len(v) for v in CLASSES.values()) == 29
# order: by the number of open sets, then by the class size
REPS = sorted(CLASSES.items(), key=lambda kv: (len(kv[0]), len(kv[1]), kv[0]))
assert [(len(k), len(v)) for k, v in REPS] == [(2, 1), (3, 3), (3, 3), (4, 3), (4, 6), (5, 3), (5, 3), (6, 6), (8, 1)]

CORNER = [(0.0, 0.0), (1.2, 0.0), (0.6, 1.0)]
RADIUS = {1: 0.17, 2: 0.29}


def hull(pts):
    """The convex hull of a list of points, by the monotone chain."""
    pts = sorted(set(pts))
    if len(pts) < 3:
        return pts

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

    lower, upper = [], []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


def rounded(points, r):
    ring = [(x + r * math.cos(t), y + r * math.sin(t)) for x, y in points
            for t in (2 * math.pi * i / 48 for i in range(48))]
    return hull([(round(a, 9), round(b, 9)) for a, b in ring])


ALT = ("Nine small drawings in a grid of three rows and three columns. Each shows three dots at the corners of a "
       "triangle inside a grey rounded triangle, the whole space. Coloured rounded outlines around one or two dots "
       "show the other open sets. The first drawing has no outlines, the last has an outline around each dot and "
       "around each pair of dots. Under each drawing is the number of topologies on three points of that shape: "
       "1, 3, 3, 3, 6, 3, 3, 6 and 1, which add up to 29.")


@figure("g1-tsp-opening", size=(FULL, 3.2), alt=ALT)
def opening(c):
    for i, (key, members) in enumerate(REPS):
        ox, oy = 2.7 * (i % 3), -2.4 * (i // 3)
        pts = [(ox + x, oy + y) for x, y in CORNER]
        c.path(rounded(pts, 0.42), color="muted", width=0.5, closed=True, fill=tint("muted", 0.9))
        for s in key:
            if 0 < len(s) < 3:
                c.path(rounded([pts[j] for j in s], RADIUS[len(s)]), color="accent", width=0.8, closed=True)
        for p in pts:
            c.point(p, r=1.5)
        c.text((ox + 0.6, oy - 0.68), f"{len(members)} {'topology' if len(members) == 1 else 'topologies'}", size="small")
