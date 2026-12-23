"""G17, Chapter 4, fig:hypg-ideal.

The ideal triangle with the corners -1, 1, infinity and its inscribed circle, in the half-plane and in the disc. The map
to the disc sends the centre i sqrt 3 of the circle to 0 and infinity to i.

The program checks the hyperbolic radius (log 3)/2 of the circle, the mutual distance arcosh(3/2) of the points of
contact, and the distance log(1 + sqrt 2) of i from the two other sides.
"""

import cmath
import math

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint


def dist(z, w):
    return math.acosh(1 + abs(z - w) ** 2 / (2 * z.imag * w.imag))


CENTRE, TOUCH = 1j * math.sqrt(3), [1j, 1 + 2j, -1 + 2j]
RING = [2j + cmath.exp(2j * math.pi * i / 90) for i in range(90)]
assert all(math.isclose(dist(CENTRE, z), math.log(3) / 2, abs_tol=1e-9) for z in RING + TOUCH)
assert math.isclose(math.log(3) / 2, 0.5493, abs_tol=5e-5)
for k in range(3):
    assert math.isclose(dist(TOUCH[k], TOUCH[k - 1]), math.acosh(1.5), abs_tol=1e-9)
assert math.isclose(math.acosh(1.5), 0.9624, abs_tol=5e-5)
NEAR = 1 + 1j * math.sqrt(2)
SHORT = min(dist(1j, 1 + 1j * t / 1000) for t in range(200, 5000))
assert math.isclose(dist(1j, NEAR), math.log(1 + math.sqrt(2)), abs_tol=1e-9)
assert dist(1j, NEAR) <= SHORT + 1e-12 and SHORT < 0.88138


def disc(z):
    return 1j * (z - CENTRE) / (z + CENTRE)


# the segment from i to 1 + i sqrt 2 lies on the circle around 1 with the radius sqrt 2
assert math.isclose(abs(1j - 1), abs(NEAR - 1), abs_tol=1e-12)
SEGMENT = [1 + math.sqrt(2) * cmath.exp(1j * math.pi * (0.75 - 0.25 * i / 30)) for i in range(31)]
MIRROR = [-z.conjugate() for z in SEGMENT]
assert abs(SEGMENT[0] - 1j) < 1e-12 and abs(SEGMENT[-1] - NEAR) < 1e-12
FLOOR = [cmath.exp(1j * math.pi * i / 80) for i in range(81)]
HIGH = 400.0
WALL = [1 + 1j * math.sinh(math.asinh(HIGH) * i / 200) for i in range(201)]
ALT = ("Two drawings of a triangle whose three corners are at infinity, with a circle inside that touches the three "
       "sides. Left: two vertical half-lines and a half-circle on a horizontal line. Right: three arcs in a disc that "
       "meet on its edge. In both, two coloured arcs lead from the lowest point of the inner circle to the two other "
       "sides and end a little below the points where the circle touches these sides.")


def xy(pts):
    return [(z.real, z.imag) for z in pts]


@figure("g17-hypg-ideal", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def ideal(a, b):
    a.view(-2.0, 2.0, -0.42, 3.58)
    a.path([(-2, 0), (2, 0)], color="muted", width=0.8)
    a.path(xy(FLOOR) + [(-1, 3.58), (1, 3.58)], color=None, closed=True, fill=tint("accent", 0.88))
    a.path(xy(FLOOR), color="ink", width=1.1)
    for x in (-1, 1):
        a.path([(x, 0), (x, 3.58)], color="ink", width=1.1)
        a.point((x, 0), str(x), pos="below", r=1.7)
    b.view(-1.12, 1.12, -1.12, 1.12)
    b.circle((0, 0), 1.0, color="muted", width=0.8)
    edges = [[disc(z) for z in FLOOR], [disc(z) for z in WALL], [disc(-z.conjugate()) for z in WALL]]
    b.path(xy(edges[0][::-1] + edges[1] + edges[2][::-1]), color=None, closed=True, fill=tint("accent", 0.88))
    for e in edges:
        b.path(xy(e), color="ink", width=1.1)
    for z, name, pos in ((disc(-1 + 0j), "-1", "below left"), (disc(1 + 0j), "1", "below right"),
                         (1j, r"\infty", "above")):
        b.point((z.real, z.imag), name, pos=pos, r=1.7)
    a.circle((0, 2), 1.0, color="ink", width=0.7)
    b.circle((0, 0), abs(disc(1j)), color="ink", width=0.7)
    for panel, f in ((a, lambda z: z), (b, disc)):
        for s in (SEGMENT, MIRROR):
            panel.path(xy([f(z) for z in s]), color="accent", width=1.8)
        for z in TOUCH:
            panel.point((f(z).real, f(z).imag), r=1.7)
        for z in (NEAR, -NEAR.conjugate()):
            panel.point((f(z).real, f(z).imag), color="accent", r=1.7)
    a.label((0, 1), "i", pos="below")
    a.label((1, 2), "1 + 2i", pos="right")
    a.label((1, math.sqrt(2)), r"1 + i\sqrt2", pos="right", color="accent")
    p = disc(1j)
    b.label((p.real, p.imag), "i", pos="below")
    a.caption = "the half-plane"
    b.caption = "the disc"
