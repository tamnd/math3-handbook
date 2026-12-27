"""G16, Chapter 5, fig:momt-archimedes. A zone of the unit sphere, the band on the cylinder, and the interval of 2 pi h.

The sphere and the cylinder are seen from 20 degrees above the equator. The program asserts by a sum over small pieces
that the zone and the band between the heights 0.1 and 0.6 have the area 2 pi (0.6 - 0.1), the length of the marked
part of the interval.
"""

import math

import numpy as np

from mhb.figlib import figure, style

EL = math.radians(20)
VIEW = np.array([math.cos(EL), 0.0, math.sin(EL)])
LOW, HIGH = 0.1, 0.6
RIGHT = math.pi / 2


def space(r, th, h):
    return np.array([r * np.cos(th), r * np.sin(th), h + 0 * np.asarray(th)])


def flat(p):
    return np.array([p[1], -math.sin(EL) * p[0] + math.cos(EL) * p[2]]).T


def area(r, n=400):
    """The area of the surface with the radius r(h) between the two heights, from triangles."""
    H, T = np.meshgrid(np.linspace(LOW, HIGH, n + 1), np.linspace(0, 2 * math.pi, n + 1), indexing="ij")
    p = np.moveaxis(np.array([r(H) * np.cos(T), r(H) * np.sin(T), H]), 0, -1)
    a, b, c, d = p[:-1, :-1], p[1:, :-1], p[1:, 1:], p[:-1, 1:]
    size = lambda u, v: np.linalg.norm(np.cross(u, v), axis=-1).sum() / 2
    return size(b - a, c - a) + size(c - a, d - a)


ball = lambda h: np.sqrt(1 - h * h)
assert math.isclose(area(ball), 2 * math.pi * (HIGH - LOW), rel_tol=1e-4)
assert math.isclose(area(lambda h: 1 + 0 * h), 2 * math.pi * (HIGH - LOW), rel_tol=1e-4)


def end(h):
    """The largest angle at which the circle of height h on the sphere is visible."""
    return math.acos(-math.tan(EL) * h / ball(h))


def front(h, n=80):
    e = end(h)
    p = space(ball(h), np.linspace(-e, e, n), h)
    assert abs(VIEW @ p[:, -1]) < 1e-12 and math.isclose(np.hypot(*flat(p)[-1]), 1)
    return flat(p)


ALT = ("Three panels. The first shows a sphere with a shaded zone between two horizontal circles above the equator. "
       "The second shows an upright cylinder of the same width and height with a shaded band between the same two "
       "heights. The third shows a vertical segment from minus 2 pi to 2 pi with a thick part above the middle, "
       "between the values 2 pi h 1 and 2 pi h 2.")


def ring(c, r, h, color="ink", width=style.VECTOR, back=True):
    c.path(flat(space(r, np.linspace(-RIGHT, RIGHT, 60), h)), color=color, width=width)
    if back:
        c.path(flat(space(r, np.linspace(RIGHT, 3 * RIGHT, 60), h)), color="muted", width=style.CTRL, dash="dashed")


@figure("g16-momt-archimedes", size=(5.3, 2.05), panels=3, alt=ALT)
def draw(a, b, c):
    lo, hi = front(LOW), front(HIGH)
    ang = lambda q: math.atan2(q[1], q[0])
    side = np.linspace(ang(lo[-1]), ang(hi[-1]), 30)
    arc = np.stack([np.cos(side), np.sin(side)], axis=-1)
    a.region(np.concatenate([lo, arc, hi[::-1], arc[::-1] * [-1, 1]]), color="series1", k=0.65)
    a.circle((0, 0), 1, color="ink", width=style.VECTOR)
    for h, z in ((LOW, lo), (HIGH, hi)):
        a.path(z, color="series1", width=1.2)
        e = end(h)
        a.path(flat(space(ball(h), np.linspace(e, 2 * math.pi - e, 60), h)), color="muted", width=style.CTRL,
               dash="dashed")
    th = np.linspace(-RIGHT, RIGHT, 60)
    b.region(np.concatenate([flat(space(1, th, LOW)), flat(space(1, th[::-1], HIGH))]), color="series1", k=0.65)
    ring(b, 1, -1)
    ring(b, 1, LOW, "series1", 1.2)
    ring(b, 1, HIGH, "series1", 1.2)
    b.path(flat(space(1, np.linspace(0, 4 * RIGHT, 120), 1)), color="ink", width=style.VECTOR, closed=True)
    for y in (-1, 1):
        b.segment(flat(space(1, y * RIGHT, -1)), flat(space(1, y * RIGHT, 1)))
    k = math.cos(EL)
    c.segment((0, -k), (0, k), color="ink", width=style.VECTOR)
    c.segment((0, LOW * k), (0, HIGH * k), color="series1", width=3)
    for h, s in ((-1, r"-2\pi"), (LOW, r"2\pi h_1"), (HIGH, r"2\pi h_2"), (1, r"2\pi")):
        c.segment((-0.05, h * k), (0.05, h * k), color="ink", width=style.VECTOR)
        c.label((0.05, h * k), s, pos="right", color="series1" if 0 < h < 1 else "ink", size="footnotesize")
    for p in (a, b, c):
        p.view(-1.12, 1.12, -1.32, 1.32)
    a.caption = "the zone"
    b.caption = "the band"
    c.caption = r"the values of $H = 2\pi h$"
