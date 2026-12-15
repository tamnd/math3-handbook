"""N2, Chapter 15, fig:sg-curl-paddle.

Two fields in the plane z = 0, seen from above, on the square [-1.6, 1.6]^2: (a) the rigid rotation F = (-y, x) and
(b) the vortex G = (-y, x)/(x^2 + y^2). Each panel shows the field at the points of a grid as arrows of 0.22 times
the true length (only at the grid points at a distance of at most 1.7 from the origin, and for G at least 0.55),
three dashed flow circles of radii 0.5, 1 and 1.5, and a paddle wheel of radius 0.3 at (1, 0). In (a) a curved arrow
shows that the wheel turns counterclockwise; in (b) the wheel stays still. The two velocity arrows on each wheel are
the field at the inner and the outer paddle tips, (0.7, 0) and (1.3, 0), at 0.33 times the true length.

The method: plain drawing in the plane. The program checks with central differences that the scalar curl of F is 2
and that the scalar curl of G is 0 at the grid points, and it checks the speeds at the paddle tips: for F the outer
tip is faster, for G the inner tip is faster.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def rot(p):
    return np.array([-p[1], p[0]])


def vortex(p):
    return rot(p) / (p[0] ** 2 + p[1] ** 2)


def scurl(F, p, h=1e-5):
    p = np.asarray(p, float)
    dx, dy = np.array([h, 0]), np.array([0, h])
    return (F(p + dx)[1] - F(p - dx)[1]) / (2 * h) - (F(p + dy)[0] - F(p - dy)[0]) / (2 * h)


GRID = [np.array([x, y]) for x in np.linspace(-1.5, 1.5, 7) for y in np.linspace(-1.5, 1.5, 7)]
for p in GRID:
    assert abs(scurl(rot, p) - 2) < 1e-6
    if np.linalg.norm(p) > 0.4:
        assert abs(scurl(vortex, p)) < 1e-5
IN, OUT, HUB = np.array([0.7, 0.0]), np.array([1.3, 0.0]), np.array([1.0, 0.0])
assert np.linalg.norm(rot(OUT)) > np.linalg.norm(rot(IN))
assert np.linalg.norm(vortex(IN)) > np.linalg.norm(vortex(OUT))
SCALE = 0.22
ALT = ("Two square panels of arrows that circle the origin counterclockwise. In the left panel the arrows grow "
       "longer away from the origin; a small paddle wheel on the right side has a curved arrow around it, so it "
       "turns. In the right panel the arrows are long near the origin and short far away; the same paddle wheel "
       "has no curved arrow and does not turn.")


def panel(c, F, near):
    for r0 in (0.5, 1.0, 1.5):
        c.circle((0, 0), r0, color="muted", width=0.4, dash="dashed")
    for p in GRID:
        if np.linalg.norm(p) < near or np.linalg.norm(p) > 1.7 or np.linalg.norm(p - HUB) < 0.4:
            continue
        c.arrow(p, p + SCALE * F(p), color="muted", width=0.6)
    c.circle(HUB, 0.3, color="ink", width=0.5)
    for a in (0, 90, 180, 270):
        t = math.radians(a)
        c.segment(HUB, HUB + 0.3 * np.array([math.cos(t), math.sin(t)]), color="ink", width=0.9)
    for p in (IN, OUT):
        c.arrow(p, p + 1.5 * SCALE * F(p), color="accent", width=1.0)
    c.point((0, 0), r=1.2)
    c.view(-1.75, 1.75, -1.75, 1.75)


@figure("n2-curl-paddle", size=(FULL, 2.6), panels=2, alt=ALT)
def paddle(a, b):
    panel(a, rot, 0.0)
    a.arc(HUB, 0.45, -50, 50, color="accent", width=1.0, arrow="->")
    a.caption = r"$(-y, x, 0)$"
    panel(b, vortex, 0.55)
    b.caption = r"$(-y, x, 0)/(x^2 + y^2)$"
