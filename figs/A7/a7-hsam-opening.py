"""A7, Chapter 9, fig:hsam-opening. The real cone xz = y^2 and the number 2n + 1 of independent forms on it.

With x = u + v and z = u - v the equation is u^2 = v^2 + y^2, a round cone around the axis v = y = 0. The program
checks the drawn points against the equation. It counts the monomials of degree n in x, y, z that y^2 does not
divide, which give a basis of the forms on the cone, and gets 2n + 1.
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


def forms(n):
    return sum(1 for a in range(n + 1) for b in range(min(n - a, 1) + 1))


N = 6
VALUES = [forms(n) for n in range(N + 1)]
assert VALUES == [2 * n + 1 for n in range(N + 1)]

ALT = ("Left, a double cone with a vertical axis, drawn by its two rim circles and its rulings, with the vertex marked. "
       "Right, a plot with n from 0 to 6 across and dots at the heights 1, 3, 5, 7, 9, 11, 13, on the thin line 2n + 1.")
COL = "accent"


@figure("a7-hsam-opening", size=(WIDE * 0.9, 2.3), panels=2, alt=ALT)
def opening(c, d):
    for h in (H, -H):
        c.path(rim(h), color=COL, width=0.8)
        for k in range(12):
            a = 2 * math.pi * k / 12
            c.segment((0, 0), project(h * math.cos(a), h * math.sin(a), h), color=tint(COL, 0.55), width=0.4)
        for s in (-1, 1):
            c.segment((0, 0), project(s * h * COS, h * SIN, h), color=COL, width=0.8)
    c.point((0, 0), color="ink")
    c.label((0, -H * (1 + B)), "xz = y^2", pos="below", size="footnotesize")
    sx, sy = 0.42, 0.17
    d.arrow((0, 0), ((N + 0.8) * sx, 0), color="muted", width=0.6)
    d.arrow((0, 0), (0, 14.5 * sy), color="muted", width=0.6)
    d.segment((0, sy), (N * sx, (2 * N + 1) * sy), color=tint(COL, 0.4), width=0.6)
    for n, v in enumerate(VALUES):
        d.point((n * sx, v * sy), color=COL, r=2.0)
        d.label((n * sx, 0), str(n), pos="below", size="scriptsize")
    for v in (1, 5, 9, 13):
        d.segment((-0.05, v * sy), (0, v * sy), color="muted", width=0.5)
        d.label((0, v * sy), str(v), pos="left", size="scriptsize", gap=4)
    d.label(((N + 0.8) * sx, 0), "n", pos="right", size="footnotesize")
    d.label((3.4 * sx, 7.8 * sy), "2n + 1", pos="left", size="footnotesize", gap=8)
