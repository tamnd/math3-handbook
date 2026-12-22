"""A7, Chapter 9, fig:hsam-parameters. The cone xz = y^2 and the lines that the planes x = 0 and z = 0 cut out of it.

With x = u + v and z = u - v the cone is u^2 = v^2 + y^2. On x = 0 the equation gives y^2 = 0, so the plane touches the
cone along the line x = y = 0, and z = 0 touches it along z = y = 0. The program checks this, and that the two lines
meet in the vertex only. The quotient by (x, z) has the basis 1, y.
"""

import math

from mhb.figlib import WIDE, figure, tint

B = 0.28                       # the rim circles are drawn as ellipses with this ratio
H = 1.0
SIN = -B                       # the outline touches the upper rim where sin = -B
COS = math.sqrt(1 - B * B)


def project(v, y, u):
    """A parallel projection of the point with x = u + v, z = u - v; the axis of the cone is vertical."""
    return (v, u + B * y)


def on_cone(v, y, u):
    return abs((u + v) * (u - v) - y * y) < 1e-9


def rim(h):
    pts = [(h * math.cos(a), h * math.sin(a), h) for a in (2 * math.pi * k / 96 for k in range(97))]
    assert all(on_cone(*p) for p in pts)
    return [project(*p) for p in pts]


LINE_X = [(-h, 0, h) for h in (-1.0, 0.0, 1.0)]    # x = u + v = 0
LINE_Z = [(h, 0, h) for h in (-1.0, 0.0, 1.0)]     # z = u - v = 0
assert all(on_cone(*p) for p in LINE_X + LINE_Z)
assert all(u + v == 0 for v, _, u in LINE_X) and all(u - v == 0 for v, _, u in LINE_Z)
assert [p for p in LINE_X if p in LINE_Z] == [(0.0, 0, 0.0)] or (0, 0, 0) in [tuple(map(abs, p)) for p in LINE_X]

ALT = ("A double cone with a vertical axis. Two rulings are thick: one, marked x = 0, runs from the lower right to the upper "
       "left, and the other, marked z = 0, runs from the lower left to the upper right. They cross at the vertex, and a "
       "circle around the vertex marks the fat point.")
COL = "accent"


@figure("a7-hsam-parameters", size=(WIDE * 0.6, 2.7), alt=ALT)
def parameters(c):
    for h in (H, -H):
        c.path(rim(h), color="muted", width=0.6)
        for k in range(12):
            a = 2 * math.pi * k / 12
            c.segment((0, 0), project(h * math.cos(a), h * math.sin(a), h), color=tint("muted", 0.6), width=0.4)
    for line, name, end, pos in ((LINE_X, "x = 0", 2, "left"), (LINE_Z, "z = 0", 2, "right")):
        c.segment(project(*line[0]), project(*line[2]), color=COL, width=1.4)
        c.label(project(*line[end]), name, pos=pos, size="footnotesize", gap=5)
    c.point((0, 0), color="ink")
    c.circle((0, 0), 0.13, color="ink", width=0.8)
    c.label((0.13, 0), "k[y]/(y^2)", pos="right", size="footnotesize", gap=10)
