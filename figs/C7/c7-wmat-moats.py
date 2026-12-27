"""C7, Chapter 5, fig:wmat-moats. Eight points in the plane with a disk around each point and one moat.

The radii and the width of the moat come from the algorithm of the chapter for the rounded distances. The program checks
with a tolerance that no two regions overlap, that the four pairs of the matching are tight, and by a complete search that
the matching is the cheapest one."""

from itertools import combinations
from math import cos, dist, hypot, pi, sin

from mhb.figlib import FULL, figure, tint

PT = [(8.5, 2), (5, 2), (3, 0), (9.5, 0.5), (2.5, 4), (2, 0), (10, 2), (5.5, 1)]
Y = [0.8608, 0.5381, 0.5, 0.942, 2.6635, 0.5, 0.6392, 0.58]
S, W = {0, 3, 6}, 1.7215
M = [(0, 7), (1, 4), (2, 5), (3, 6)]
TOL = 0.002


def load(u, v):
    return Y[u] + Y[v] + (W if (u in S) != (v in S) else 0)


for u, v in combinations(range(8), 2):
    assert load(u, v) <= dist(PT[u], PT[v]) + TOL
for u, v in M:
    assert abs(load(u, v) - dist(PT[u], PT[v])) <= TOL


def pairings(left):
    if not left:
        yield 0.0
        return
    for b in left[1:]:
        for rest in pairings([v for v in left if v not in (left[0], b)]):
            yield dist(PT[left[0]], PT[b]) + rest


COST = sum(dist(PT[u], PT[v]) for u, v in M)
assert abs(min(pairings(list(range(8)))) - COST) < 1e-9 and abs(sum(Y) + W - COST) <= 4 * TOL
assert sum((u in S) != (v in S) for u, v in M) == 1

ALT = ("Eight points in the plane, each in the center of a gray disk. No two disks overlap, and some touch. A light region with a "
       "dashed border surrounds the three disks at the right. Four thick lines join the points in pairs. Three of them run only "
       "through disks. The fourth one starts in a disk at the right, crosses the light region once and ends in a disk left of it.")


def outline(points, radii):
    """The parts of the circles around the points that are the border of their union."""
    n = 720
    for i, (p, r) in enumerate(zip(points, radii)):
        ring = [(p[0] + r * cos(2 * pi * k / n), p[1] + r * sin(2 * pi * k / n)) for k in range(n)]
        out = [all(hypot(x - q[0], y - q[1]) >= s - 1e-9 for j, (q, s) in enumerate(zip(points, radii)) if j != i)
               for x, y in ring]
        for k in [k for k in range(n) if out[k] and not out[k - 1]]:
            piece = []
            while out[k % n]:
                piece.append(ring[k % n])
                k += 1
            yield piece


@figure("c7-wmat-moats", size=(FULL, 2.9), alt=ALT)
def moats(c):
    inside = sorted(S)
    for v in inside:
        c.circle(PT[v], Y[v] + W, color=None, fill=tint("accent", 0.88))
    for piece in outline([PT[v] for v in inside], [Y[v] + W for v in inside]):
        c.path(piece, color="accent", width=0.8, dash="dashed")
    for p, r in zip(PT, Y):
        c.circle(p, r, color="muted", fill=tint("muted", 0.7), width=0.4)
    for u, v in M:
        c.segment(PT[u], PT[v], color="accent", width=1.9)
    for p in PT:
        c.point(p, r=2.2)
