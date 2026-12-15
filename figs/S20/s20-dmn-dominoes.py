"""S20, Chapter 8, fig:dmn-dominoes (02-dmn-principle.md).

Six dominoes of width W and height H in each panel; domino i turns clockwise about its bottom right corner by the
angle t[i]. (a) The dominoes stand at 0, 0.75, 1.5, 2.25 and, after a gap, at 4.6 and 5.35. Domino 4 lies flat in
the gap (angle 90 degrees), and dominoes 1 to 3 lean on the next one: the top right corner of each lies on the left
face of the next. (b) All six stand at steps of 0.75, and nothing moves. (c) Domino 6 lies flat and dominoes 1 to 5
lean on the next one. The angles are found by bisection. Fallen dominoes are dark, standing ones light.
"""
import math

from mhb.figlib import FULL, figure

W, H = 0.22, 1.3
CLOSE = [0.75 * i for i in range(6)]
GAP = [0.0, 0.75, 1.5, 2.25, 4.6, 5.35]


def corners(x, t):
    px = x + W
    return [(px + dx * math.cos(t) + dy * math.sin(t), -dx * math.sin(t) + dy * math.cos(t))
            for dx, dy in ((-W, 0), (0, 0), (0, H), (-W, H))]


def side(x, t, y, s):
    a, d = corners(y, s)[0], (math.sin(s), math.cos(s))
    c = corners(x, t)[2]
    return d[0] * (c[1] - a[1]) - d[1] * (c[0] - a[0])


def lean(x, y, s):
    lo, hi = 0.0, math.pi / 2 - 1e-6
    assert side(x, lo, y, s) * side(x, hi, y, s) < 0
    for _ in range(60):
        mid = (lo + hi) / 2
        if side(x, lo, y, s) * side(x, mid, y, s) <= 0:
            hi = mid
        else:
            lo = mid
    return lo


def chain(xs, last):
    """Angles: domino `last` lies flat, the ones before it lean in a chain, the ones after it stand."""
    t = [0.0] * len(xs)
    t[last] = math.pi / 2
    for i in range(last - 1, -1, -1):
        t[i] = lean(xs[i], xs[i + 1], t[i + 1])
        assert abs(side(xs[i], t[i], xs[i + 1], t[i + 1])) < 1e-9
    return t


TA, TB, TC = chain(GAP, 3), [0.0] * 6, chain(CLOSE, 5)
assert GAP[4] > GAP[3] + W + H                       # the flat domino 4 does not reach domino 5
assert abs(corners(CLOSE[5], math.pi / 2)[2][0] - (CLOSE[5] + W + H)) < 1e-9


def draw(c, xs, ts, push):
    for x, t in zip(xs, ts):
        c.region(corners(x, t), color="accent", k=0.35 if t > 0 else 0.85, edge="ink")
    c.segment((-0.5, 0), (6.3, 0), color="muted")
    if push:
        c.arrow((-0.55, 1.0), (-0.05, 1.0), color="ink")


@figure("s20-dmn-dominoes", size=(FULL, 1.3), panels=3, alt="Three rows of six dominoes. Left: the first three lean on each other and the fourth lies flat in a gap, while the last two still stand. Middle: all six stand close and nothing pushes them. Right: the first is pushed, five lean on each other and the last lies flat.")
def dominoes(a, b, c):
    draw(a, GAP, TA, True)
    a.caption = "a push, a gap"
    draw(b, CLOSE, TB, False)
    b.caption = "no push"
    draw(c, CLOSE, TC, True)
    c.caption = "a push, no gap"
