"""N23, Chapter 5, fig:asxp-turn. Rays of integration in the plane of t, and the half-planes in the plane of z.

The integral of e^(-zt) f(t) over arg t = phi converges for Re(z e^(i phi)) > 0, that is |arg z + phi| < 90 degrees. The
program checks this on a grid, and that the half-planes for phi = 0, 50, -50 degrees cover |arg z| < 140 degrees and
nothing more.
"""

import cmath
import math

from mhb.figlib import FULL, figure, tint

BETA, B1 = 60, 50
RAYS = ((0, "series1", r"\varphi = 0"), (B1, "series2", r"\varphi = \beta'"), (-B1, "series3", r"\varphi = -\beta'"))


def converges(z, phi):
    return (z * cmath.exp(1j * math.radians(phi))).real > 1e-12


for _d in range(-179, 180):
    _z = cmath.rect(1, math.radians(_d))
    assert all(converges(_z, phi) == (abs(_d + phi) < 90) for phi, _, _ in RAYS)
    assert any(converges(_z, phi) for phi, _, _ in RAYS) == (abs(_d) < 90 + B1)


def at(r, deg):
    return (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))


ALT = ("Left: a light sector that is open to the right, between -60 and 60 degrees, with three arrows from 0 in the "
       "directions 0, 50 and -50 degrees. Right: three half-discs around 0 overlap, one for each path. They are "
       "bounded by lines through 0, and each has an arrow in its middle direction: 0, 50 and -50 degrees. Together they "
       "leave out a wedge of 80 degrees around the negative axis.")


@figure("n23-asxp-turn", size=(FULL, 2.5), alt=ALT, panels=2)
def turn(left, right):
    r = 3.0
    left.view(-1.9, 4.6, -3.1, 3.1)
    left.region([(0, 0)] + [at(r, t) for t in range(-BETA, BETA + 1, 2)], color="muted", k=0.82)
    left.arrow((-1.6, 0), (3.9, 0), color="muted", width=0.5)
    left.label((-1.7, 2.6), "t", pos="center", size="small")
    for t in (BETA, -BETA):
        left.segment((0, 0), at(r, t), color="muted", width=0.7, dash="dashed")
    left.label(at(r, BETA), r"\beta", pos="above", size="footnotesize", gap=2)
    left.label(at(r, -BETA), r"-\beta", pos="below", size="footnotesize", gap=2)
    for phi, col, name in RAYS:
        left.arrow((0, 0), at(2.7, phi), color=col, width=1.3)
        left.label(at(2.7, phi), name, pos="above right" if phi == 0 else "right", size="scriptsize", color=col, gap=4)
    right.view(-3.4, 5.0, -3.1, 3.1)
    for phi, col, _ in RAYS:
        right.path([at(r, t) for t in range(-90 - phi, 91 - phi, 2)], color=None, closed=True, fill=tint(col, 0.6),
                   opacity=0.35, layer=1)
    right.arrow((-3.2, 0), (4.4, 0), color="muted", width=0.5)
    right.label((-3.0, 2.6), "z", pos="center", size="small")
    for phi, col, name in RAYS:
        right.segment(at(r, 90 - phi), at(r, -90 - phi), color=col, width=0.8, dash="dashed")
        right.arrow((0, 0), at(3.4, -phi), color=col, width=1.3)
        right.label(at(3.4, -phi), name, pos="above right" if phi == 0 else "right", size="scriptsize", color=col, gap=3)
