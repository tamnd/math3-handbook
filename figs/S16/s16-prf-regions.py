"""S16, Chapter 1, fig:prf-opening and fig:prf-six-points.

fig:prf-opening: points on a circle, each pair joined by a chord, for 1 to 5 points: 1, 2, 4, 8 and 16 regions.
fig:prf-six-points: six points on a circle. (a) Points in general position: 31 regions. (b) The corners of a regular
hexagon: three chords meet at the centre, and there are only 30 regions.

Method: the regions inside the circle are counted with Euler's formula F = E - V + 1, where V is the number of
points (on the circle and where chords cross) and E the number of arcs and chord pieces. count() computes them, and
the script asserts the numbers that the text quotes.
"""
import itertools
import math

from mhb.figlib import FULL, figure


def on_circle(degs):
    return [(math.cos(math.radians(d)), math.sin(math.radians(d))) for d in degs]


def cross(p, q, r, s):
    """The point where the chords pq and rs cross inside the circle, or None."""
    d = (q[0] - p[0]) * (s[1] - r[1]) - (q[1] - p[1]) * (s[0] - r[0])
    if abs(d) < 1e-12:
        return None
    t = ((r[0] - p[0]) * (s[1] - r[1]) - (r[1] - p[1]) * (s[0] - r[0])) / d
    u = ((r[0] - p[0]) * (q[1] - p[1]) - (r[1] - p[1]) * (q[0] - p[0])) / d
    if 1e-9 < t < 1 - 1e-9 and 1e-9 < u < 1 - 1e-9:
        return (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))
    return None


def count(pts):
    """The number of regions inside the circle cut by all chords between the points."""
    n = len(pts)
    if n < 2:
        return 1
    chords = list(itertools.combinations(range(n), 2))
    inner = []
    on = {c: set() for c in chords}
    for c1, c2 in itertools.combinations(chords, 2):
        x = cross(pts[c1[0]], pts[c1[1]], pts[c2[0]], pts[c2[1]])
        if x is None:
            continue
        k = next((i for i, y in enumerate(inner) if math.dist(x, y) < 1e-7), None)
        if k is None:
            inner.append(x)
            k = len(inner) - 1
        on[c1].add(k)
        on[c2].add(k)
    v = n + len(inner)
    e = n + sum(1 + len(s) for s in on.values())
    return e - v + 1


def draw(c, pts, r=1.0):
    c.circle((0, 0), r, color="ink")
    for i, j in itertools.combinations(range(len(pts)), 2):
        c.segment(pts[i], pts[j], color="series1", width=0.6)
    for p in pts:
        c.point(p, r=2.0)


GENERAL = [[90], [90, 250], [90, 210, 330], [80, 170, 260, 345], [90, 160, 230, 300, 20]]
assert [count(on_circle(d)) for d in GENERAL] == [1, 2, 4, 8, 16]
SIX = [80, 130, 195, 250, 310, 15]
assert count(on_circle(SIX)) == 31
assert count(on_circle([0, 60, 120, 180, 240, 300])) == 30


ALT_PRF_OPENING = ("Five circles in a row, with 1, 2, 3, 4 and 5 dots on them, and lines joining every pair of "
                   "dots. Labels below: (a) 1 region, (b) 2 regions, (c) 4 regions, (d) 8 regions, (e) 16 regions. "
                   "In (e) the lines form a star inside a pentagon.")


@figure("s16-prf-opening", size=(FULL, 1.45), panels=5, alt=ALT_PRF_OPENING)
def opening(*cs):
    for c, d in zip(cs, GENERAL):
        draw(c, on_circle(d))
        n = len(d)
        c.caption = f"{count(on_circle(d))} region{'s' if n > 1 else ''}"


ALT_PRF_SIX_POINTS = ("Two circles, each with 6 dots joined in pairs by lines. (a) 31 regions: the dots are "
                      "unevenly spaced. (b) 30 regions: the dots are evenly spaced, and the three longest lines "
                      "pass through a coloured dot at the centre.")


@figure("s16-prf-six-points", size=(3.6, 1.9), panels=2, alt=ALT_PRF_SIX_POINTS)
def six_points(a, b):
    draw(a, on_circle(SIX))
    a.caption = "31 regions"
    draw(b, on_circle([0, 60, 120, 180, 240, 300]))
    b.point((0, 0), r=2.4, color="series2")
    b.caption = "30 regions"
