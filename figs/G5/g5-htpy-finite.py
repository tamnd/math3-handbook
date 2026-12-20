"""G5, Chapter 1, fig:htpy-finite. Finite spaces as Hasse diagrams, and the removal of a beat point.

(a) The space X of five points a, b, c, d, e with a, b < c, d and c < e: the four point circle S with a point e
added above c. (b) The removal of e: the map that sends e to c and fixes the other points is a deformation
retraction of X onto S. (c) The four point circle S, drawn as a circle: the open points a and b are two open arcs and
the closed points c and d join their ends.

The program computes the beat points from the order, as alg:htpy-core does: x is a down beat point when the set of
points below x has a greatest element, and an up beat point when the set of points above x has a least element. It
checks that e is a down beat point and c an up beat point of X, that there are no others, that S has no beat point,
and that the map e -> c keeps the order and is comparable with the identity (lem:htpy-finite-order-homotopy).
"""

import math

from mhb.figlib import FULL, figure

COVERS = {("a", "c"), ("a", "d"), ("b", "c"), ("b", "d"), ("c", "e")}


def order(points, covers):
    le = {(x, x) for x in points} | set(covers)
    while True:
        more = {(x, z) for x, y in le for y2, z in le if y == y2} - le
        if not more:
            return le
        le |= more


def beat_points(points, le):
    out = {}
    for x in points:
        below = [y for y in points if (y, x) in le and y != x]
        above = [y for y in points if (x, y) in le and y != x]
        if below and any(all((z, m) in le for z in below) for m in below):
            out[x] = "down"
        if above and any(all((m, z) in le for z in above) for m in above):
            out[x] = "up"
    return out


X = ["a", "b", "c", "d", "e"]
LE = order(X, COVERS)
assert beat_points(X, LE) == {"e": "down", "c": "up"}
S = ["a", "b", "c", "d"]
LS = {(x, y) for x, y in LE if x in S and y in S}
assert beat_points(S, LS) == {}
r = {"a": "a", "b": "b", "c": "c", "d": "d", "e": "c"}
assert all((r[x], r[y]) in LE for x, y in LE)          # r keeps the order, so it is continuous
assert all((r[x], x) in LE for x in X)                  # r <= id, so r is homotopic to the identity

POS = {"a": (0, 0), "b": (1, 0), "c": (0, 1), "d": (1, 1), "e": (0, 2)}
ALT = ("Three pictures. On the left a Hasse diagram of five points: a and b at the bottom, c and d above them, each "
       "joined to both, and e above c. In the middle the same diagram with e grey and an arrow from e down to c. On "
       "the right a circle cut into two arcs a and b by two dots c and d.")


def hasse(c, points, covers, grey=()):
    for x, y in covers:
        if x in points and y in points:
            col = "muted" if x in grey or y in grey else "ink"
            c.segment(POS[x], POS[y], color=col, width=0.4 if col == "muted" else 0.8,
                      dash="dashed" if col == "muted" else "solid")
    for x in points:
        col = "muted" if x in grey else "accent"
        c.point(POS[x], x, pos="below" if POS[x][1] == 0 else "left" if POS[x][0] == 0 else "right",
                color=col, lcolor="ink" if col == "accent" else col, r=2.0)


@figure("g5-htpy-finite", size=(FULL * 0.85, 1.9), panels=3, alt=ALT)
def plot(a, b, c):
    hasse(a, X, COVERS)
    hasse(b, X, COVERS, grey=("e",))
    b.arrow((0.08, 1.88), (0.08, 1.12), color="ink", width=0.6)

    R = 0.85
    cx, cy = 0.5, 1.0
    c.arc((cx, cy), R, 95, 265, color="accent", width=1.4)
    c.arc((cx, cy), R, -85, 85, color="accent", width=1.4)
    c.point((cx, cy + R), "c", pos="above", r=2.0)
    c.point((cx, cy - R), "d", pos="below", r=2.0)
    c.label((cx - R * math.cos(0), cy), "a", pos="left")
    c.label((cx + R, cy), "b", pos="right")
