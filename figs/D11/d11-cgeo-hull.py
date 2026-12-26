"""D11, Chapter 10, fig:cgeo-hull. A set of points, its convex hull, and the monotone chain at work.

Left: twelve points and their convex hull. The corners of the hull are the filled dots, and every other point lies
inside some triangle of three corners. Right: the same points sorted from left to right while the lower chain is
built. The new point r makes a turn to the right with the last two points of the chain, so the last point leaves the
chain (the dashed edges), and r joins the chain. The method: the program builds the hull by the monotone chain,
checks that each point is a corner exactly when it lies in no triangle of three other points, and records the first
moment at which the lower chain drops a point.
"""

import itertools

from mhb.figlib import FULL, figure

PTS = [(0.0, 1.0), (0.8, 0.1), (1.6, 2.2), (1.9, 0.9), (2.6, -0.4), (3.0, 1.6), (3.7, 2.6), (4.1, 0.5),
       (4.6, 1.7), (5.2, -0.1), (5.6, 1.3), (2.3, 2.9)]
PTS.sort()


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


for a, b, c in itertools.combinations(PTS, 3):
    assert abs(cross(a, b, c)) > 0.1


def hull(p):
    h = []
    for a in p:
        while len(h) >= 2 and cross(h[-2], h[-1], a) <= 0:
            h.pop()
        h.append(a)
    low = len(h) + 1
    for a in reversed(p[:-1]):
        while len(h) >= low and cross(h[-2], h[-1], a) <= 0:
            h.pop()
        h.append(a)
    return h[:-1]


def inside(d, a, b, c):
    s = [cross(a, b, d), cross(b, c, d), cross(c, a, d)]
    return all(x > 0 for x in s) or all(x < 0 for x in s)


H = hull(PTS)
for d in PTS:
    others = [p for p in PTS if p != d]
    assert (d in H) != any(inside(d, *t) for t in itertools.combinations(others, 3))

# the lower chain up to its first pop
CHAIN, DROP, NEW = [], None, None
for a in PTS:
    if len(CHAIN) >= 2 and cross(CHAIN[-2], CHAIN[-1], a) <= 0:
        DROP, NEW = CHAIN[-1], a
        break
    CHAIN.append(a)
assert DROP is not None and len(CHAIN) >= 3
KEPT = CHAIN[:-1]

ALT = ("Left: twelve dots, with a closed convex polygon through some of them; the polygon corners are filled dots "
       "and the dots inside are hollow. Right: the same dots. A solid segment runs from the leftmost dot to the next "
       "corner of the chain. Two dashed segments, from this corner up to a dot q and from q down to a dot r, form a "
       "right turn, and a new solid segment runs from the corner to r.")


@figure("d11-cgeo-hull", size=(FULL, 2.2), panels=2, alt=ALT)
def hull_fig(left, right):
    left.polygon(H + [H[0]], fill="light", color="ink", width=1.0)
    for p in PTS:
        left.point(p, hollow=p not in H, r=2.0)
    for p in PTS:
        right.point(p, hollow=True, r=1.8)
    right.path(KEPT, color="ink", width=1.2)
    right.path([KEPT[-1], DROP, NEW], color="muted", width=0.9, dash="dashed")
    right.segment(KEPT[-1], NEW, color="accent", width=1.4)
    for p in KEPT + [NEW]:
        right.point(p, r=2.0)
    right.label(NEW, "r", pos="below right")
    right.label(DROP, "q", pos="above")
