"""P1, Chapter 7, fig:jd-bertrand-chords. Bertrand's three ways to draw a random chord of the unit circle.

Panel (a): two endpoints, each uniform on the circle. Panel (b): a uniform direction and a distance from the centre
that is uniform on [0, 1]. Panel (c): a midpoint that is uniform in the disc. Each panel draws 40 chords from a fixed
seed; a chord longer than the side sqrt(3) of the inscribed triangle is dark. The program checks with 40000 chords
per model that the fractions of long chords are near 1/3, 1/2 and 1/4.
"""

import math
import random

from mhb.figlib import FULL, figure, style, tint

SIDE = math.sqrt(3)


def from_distance(d, phi):
    """The chord at the distance d from the centre, with the normal direction phi."""
    h = math.sqrt(max(0.0, 1 - d * d))
    mx, my = d * math.cos(phi), d * math.sin(phi)
    ux, uy = -math.sin(phi), math.cos(phi)
    return (mx - h * ux, my - h * uy), (mx + h * ux, my + h * uy)


def endpoints(r):
    a, b = 2 * math.pi * r.random(), 2 * math.pi * r.random()
    return (math.cos(a), math.sin(a)), (math.cos(b), math.sin(b))


def radius(r):
    return from_distance(r.random(), 2 * math.pi * r.random())


def midpoint(r):
    x, y = 1.0, 1.0
    while x * x + y * y >= 1:
        x, y = 2 * r.random() - 1, 2 * r.random() - 1
    return from_distance(math.hypot(x, y), math.atan2(y, x))


def length(c):
    return math.dist(c[0], c[1])


MODELS = [endpoints, radius, midpoint]
EXACT = [1 / 3, 1 / 2, 1 / 4]
for m, p in zip(MODELS, EXACT):
    r = random.Random(17)
    f = sum(length(m(r)) > SIDE for _ in range(40000)) / 40000
    assert abs(f - p) < 0.01, (m.__name__, f)

CHORDS = []
for i, m in enumerate(MODELS):
    r = random.Random(2026 + i)
    CHORDS.append([m(r) for _ in range(40)])
LONG = [sum(length(c) > SIDE for c in cs) for cs in CHORDS]
assert LONG == [14, 21, 11], LONG

TRI = [(math.cos(a), math.sin(a)) for a in (math.pi / 2, math.pi / 2 + 2 * math.pi / 3, math.pi / 2 + 4 * math.pi / 3)]
CAPS = [r"endpoints: $\frac13$", r"distance: $\frac12$", r"midpoint: $\frac14$"]

ALT = ("Three unit circles, each with 40 chords. Long chords are dark, short chords light. (a) Chords between two random "
       "points of the circle; about a third are dark. (b) Chords at a uniform distance from the centre; about half are "
       "dark. (c) Chords with a uniform midpoint in the disc; about a quarter are dark, and many short chords lie near "
       "the circle.")


@figure("p1-bertrand-chords", size=(FULL, 2.0), panels=3, alt=ALT)
def chords(*cs):
    for c, ch, cap in zip(cs, CHORDS, CAPS):
        for p, q in ch:
            if length((p, q)) > SIDE:
                c.segment(p, q, color="accent", width=style.VECTOR)
            else:
                c.segment(p, q, color=tint("muted", 0.45), width=style.GRID)
        c.polygon(TRI, color="ink", width=style.GRID, dash="dashed")
        c.circle((0, 0), 1, color="ink", width=style.CURVE)
        c.caption = cap
