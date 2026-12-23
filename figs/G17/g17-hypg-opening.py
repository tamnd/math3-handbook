"""G17, Chapter 4, fig:hypg-opening.

A triangle in the plane, in the tree with valence 3 and in the disc model of the hyperbolic plane. The region is the
neighbourhood of the two sides at the corner x, with the radius 1 in the plane and log(1 + sqrt 2) in the disc.

The program checks on many points of the third side how far they are from the two other sides.
"""

import cmath
import math

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

RADIUS = math.log(1 + math.sqrt(2))
assert math.isclose(RADIUS, 0.8814, abs_tol=5e-5)
TURN = [math.radians(t) for t in (90, 210, 330)]

# the plane: an equilateral triangle, and the capsules of radius 1 around two sides
PLANE = [4.6 * cmath.exp(1j * t) for t in TURN]


def far(p, z, w):
    # the Euclidean distance of p from the segment
    t = ((p - z) * (w - z).conjugate()).real / abs(w - z) ** 2
    return abs(p - z - min(1, max(0, t)) * (w - z))


def capsule(z, w):
    u = (w - z) / abs(w - z)
    end = [w + u * cmath.exp(1j * math.pi * (i / 24 - 0.5)) for i in range(25)]
    return end + [z - u * cmath.exp(1j * math.pi * (i / 24 - 0.5)) for i in range(25)]


THIRD = [PLANE[1] + (PLANE[2] - PLANE[1]) * i / 400 for i in range(401)]
OUT = [p for p in THIRD if min(far(p, PLANE[0], PLANE[1]), far(p, PLANE[0], PLANE[2])) > 1]
assert len(OUT) > 200 and all(q in OUT for q in THIRD[THIRD.index(OUT[0]):THIRD.index(OUT[-1]) + 1])


# the disc
def shift(z, v):
    return (v + z) / (1 + z.conjugate() * v)


def dist(z, w):
    return 2 * math.atanh(abs((w - z) / (1 - z.conjugate() * w)))


def frame(z, w):
    u = (w - z) / (1 - z.conjugate() * w)
    return dist(z, w), u / abs(u)


def geodesic(z, w, n=60):
    length, u = frame(z, w)
    return [shift(z, math.tanh(length * i / n / 2) * u) for i in range(n + 1)]


def band(z, w, r, n=60):
    # the points at the distance r from the segment, once around
    length, u = frame(z, w)
    h = math.tanh(r / 2)
    side = [shift(math.tanh(length * i / n / 2) + 0j, 1j * h) for i in range(n + 1)]
    cap = [h * cmath.exp(1j * math.pi * (0.5 + i / 24)) for i in range(25)]
    end = [shift(math.tanh(length / 2) + 0j, -h * cmath.exp(1j * math.pi * (0.5 + i / 24))) for i in range(25)]
    around = cap + [v.conjugate() for v in side] + end + side[::-1]
    return [shift(z, u * v) for v in around]


DISC = [math.tanh(1.8) * cmath.exp(1j * t) for t in TURN]
SIDES = [geodesic(DISC[0], DISC[1], 400), geodesic(DISC[0], DISC[2], 400)]
WORST = max(min(dist(p, q) for s in SIDES for q in s) for p in geodesic(DISC[1], DISC[2]))
assert 0.7 < WORST < RADIUS
for p in band(DISC[0], DISC[1], RADIUS):
    assert math.isclose(min(dist(p, q) for q in SIDES[0]), RADIUS, abs_tol=1e-3)


# the tree: a vertex is a word, with three branches at the empty word and two at each other vertex
def kids(v):
    return [v + (i,) for i in range(2 if v else 3)]


def place(v):
    if not v:
        return 0j
    lo, hi = 30 + 120 * v[0], 150 + 120 * v[0]
    for i in v[1:]:
        lo, hi = (lo, (lo + hi) / 2) if i == 0 else ((lo + hi) / 2, hi)
    return len(v) * cmath.exp(1j * math.radians((lo + hi) / 2))


ENDS = [(0, 1, 0, 1), (1, 0, 1, 1), (2, 1, 0, 0)]


def side(v, w):
    k = 0
    while v[:k + 1] == w[:k + 1]:
        k += 1
    return [v[:i] for i in range(len(v), k, -1)] + [w[:i] for i in range(k, len(w) + 1)]


TWO = set(side(ENDS[0], ENDS[1])) | set(side(ENDS[0], ENDS[2]))
assert set(side(ENDS[1], ENDS[2])) <= TWO
ALT = ("Three triangles with the corners x, y and z. On the left, in the plane, a coloured region lies around the two "
       "sides at x, and the thick middle part of the bottom side is far outside it. In the middle, in a tree, three "
       "ways from the corners meet in one vertex. On the right, in a disc, the three sides bend toward the centre, "
       "and the region around the two sides at x covers the bottom side.")


def xy(pts):
    return [(z.real, z.imag) for z in pts]


@figure("g17-hypg-opening", size=(FULL, 2.05), panels=3, share=False, alt=ALT)
def opening(a, b, c):
    a.view(-5.6, 5.6, -5.0, 6.2)
    b.view(-4.7, 4.7, -4.4, 5.0)
    c.view(-1.18, 1.18, -1.09, 1.27)
    for z in PLANE[1:]:
        a.path(xy(capsule(PLANE[0], z)), color=None, closed=True, fill=tint("accent", 0.75))
    for z in PLANE[1:]:
        a.path(xy([PLANE[0], z]), color="ink", width=1.1)
    a.path(xy(PLANE[1:]), color="ink", width=1.1)
    a.path(xy([OUT[0], OUT[-1]]), color="accent", width=2.4)
    words = [()]
    for _ in range(4):
        for v in words:
            for w in kids(v):
                if len(w) <= 4:
                    b.path(xy([place(v), place(w)]), color="muted", width=0.5)
        words = [w for v in words for w in kids(v)]
    for k in (1, 2):
        b.path(xy([place(v) for v in side(ENDS[0], ENDS[k])]), color=tint("accent", 0.6), width=5.0)
    b.path(xy([place(v) for v in side(ENDS[0], ENDS[1])]), color="ink", width=1.1)
    b.path(xy([place(v) for v in side(ENDS[0], ENDS[2])]), color="ink", width=1.1)
    c.circle((0, 0), 1.0, color="muted", width=0.6)
    for z in DISC[1:]:
        c.path(xy(band(DISC[0], z, RADIUS)), color=None, closed=True, fill=tint("accent", 0.75))
    for z, w in ((0, 1), (0, 2), (1, 2)):
        c.path(xy(geodesic(DISC[z], DISC[w])), color="ink", width=1.1)
    for panel, pts, sides in ((a, PLANE, ("above", "below", "below")),
                              (b, [place(v) for v in ENDS], ("above", "below", "below")),
                              (c, DISC, ("above", "below left", "below right"))):
        for p, name, pos in zip(pts, "xyz", sides):
            panel.point((p.real, p.imag), name, pos=pos, r=1.8, gap=6 if panel is c else None)
    a.caption = "the plane"
    b.caption = "a tree"
    c.caption = "the disc model"
