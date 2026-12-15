"""S20, Chapter 1, fig:npt-circles (04-npt-many-rules.md).

Points on a circle at uneven angles, joined by all chords, for 3, 4, 5 and 6 points. The program finds the crossing
points of the chords inside the circle and asserts that no three chords meet in one point. Then Euler's count for
the disc, regions = 1 + (chords) + (crossings), gives 4, 8, 16 and 31 regions.
"""
from itertools import combinations
from math import comb, cos, radians, sin

from mhb.figlib import FULL, figure

ANG = {3: [90, 210, 330], 4: [80, 170, 260, 345], 5: [90, 150, 225, 290, 350], 6: [95, 140, 205, 250, 320, 10]}


def pts(n):
    return [(cos(radians(a)), sin(radians(a))) for a in ANG[n]]


def cross(p, q, r, s):
    """The crossing point of the segments pq and rs inside, or None."""
    d = (q[0] - p[0]) * (s[1] - r[1]) - (q[1] - p[1]) * (s[0] - r[0])
    if abs(d) < 1e-12:
        return None
    t = ((r[0] - p[0]) * (s[1] - r[1]) - (r[1] - p[1]) * (s[0] - r[0])) / d
    u = ((r[0] - p[0]) * (q[1] - p[1]) - (r[1] - p[1]) * (q[0] - p[0])) / d
    if 1e-9 < t < 1 - 1e-9 and 1e-9 < u < 1 - 1e-9:
        return (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))
    return None


regions = {}
for n in ANG:
    P = pts(n)
    chords = list(combinations(range(n), 2))
    xs = [x for (a, b), (c_, d) in combinations(chords, 2) if (x := cross(P[a], P[b], P[c_], P[d]))]
    for x, y in combinations(xs, 2):            # no three chords through one point: all crossings distinct
        assert abs(x[0] - y[0]) + abs(x[1] - y[1]) > 1e-3
    assert len(xs) == comb(n, 4)
    regions[n] = 1 + len(chords) + len(xs)
assert [regions[n] for n in (3, 4, 5, 6)] == [4, 8, 16, 31]


@figure("s20-npt-circles", size=(FULL, 1.55), panels=4, alt="Four circles. On them 3, 4, 5 and 6 points at uneven places, each point joined to every other point by a straight chord. The chords cut the circles into 4, 8, 16 and 31 regions. No three chords pass through one point.")
def circles(*cs):
    for c, n in zip(cs, (3, 4, 5, 6)):
        c.circle((0, 0), 1, color="ink")
        P = pts(n)
        for a, b in combinations(range(n), 2):
            c.segment(P[a], P[b], color="accent")
        c.points(P, color="ink", r=1.9)
        c.caption = f"${n}$ points, ${regions[n]}$ regions"
