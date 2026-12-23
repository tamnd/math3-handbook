"""G9, Chapter 7, fig:hndl-corner. The corner between W and a handle, and the map e that makes it straight.

With (s, t) = (-r sin psi, r cos psi), 0 <= psi <= 3 pi/2, the map is e(s, t) = (r cos(2 psi/3), r sin(2 psi/3)). The set W is
s <= 0, and the brick is s >= 0, t <= 0. The curves are the levels of h = r sin(2 psi/3), the second coordinate of e. The
program checks that the ray between W and the brick goes to the ray of the angle 120 degrees, and that h is constant on the
curves of (a).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

R = 1.25


def point(r, psi):
    return np.array([-r * math.sin(psi), r * math.cos(psi)])


def e(p):
    s, t = p
    psi = math.atan2(-s, t) % (2 * math.pi)
    r = math.hypot(s, t)
    return np.array([r * math.cos(2 * psi / 3), r * math.sin(2 * psi / 3)])


assert np.allclose(point(1, math.pi), (0, -1)) and np.allclose(point(1, 1.5 * math.pi), (1, 0))
assert np.allclose(e(point(1, math.pi)), (math.cos(2 * math.pi / 3), math.sin(2 * math.pi / 3)))
LEVELS = (0.13, 0.26, 0.39)


def level(h):
    """The points with r sin(2 psi/3) = h in the disc of radius R."""
    x = math.asin(h / R)
    return [point(h / math.sin(a), 1.5 * a) for a in np.linspace(x, math.pi - x, 121)]


for h in LEVELS:
    assert np.allclose([e(p)[1] for p in level(h)], h)

ALT = ("Two panels. On the left, three quarters of a disc around a corner point C. The left half is W, the lower right quarter is "
       "the brick, and the line A between them goes down from C. Curved lines follow the boundary around the corner. On the "
       "right, a half disc over a straight line through C. The curves are now horizontal lines.")


@figure("g9-hndl-corner", size=(FULL * 0.95, 1.95), panels=2, share=False, ratios=(1.0, 1.25), alt=ALT)
def corner(a, b):
    fine = np.linspace(0, 1.5 * math.pi, 181)
    for ax, f in ((a, lambda p: p), (b, e)):
        for lo, hi, colour in ((0, math.pi, "muted"), (math.pi, 1.5 * math.pi, "series1")):
            arc = [f(point(R, x)) for x in np.linspace(lo, hi, 91)]
            if ax is b and hi > 4:
                arc[-1] = np.array([-R, 0.0])
            ax.region([(0, 0)] + arc, color=colour, k=0.84)
        for h in LEVELS:
            ax.path([(-math.sqrt(R * R - h * h), h), (math.sqrt(R * R - h * h), h)] if ax is b else level(h),
                    color="muted", width=0.6)
    a.segment((0, 0), (0, R), color="ink", width=1.3)
    a.segment((0, 0), (R, 0), color="ink", width=1.3)
    a.segment((0, 0), (0, -R), color="series2", width=1.5)
    b.segment((-R, 0), (R, 0), color="ink", width=1.3)
    b.segment((0, 0), R * np.array([math.cos(2 * math.pi / 3), math.sin(2 * math.pi / 3)]), color="series2", width=1.5)
    a.arrow((0, R), (0, R + 0.28), color="muted", width=0.6, label="t", pos="right")
    a.arrow((R, 0), (R + 0.28, 0), color="muted", width=0.6, label="s", pos="above")
    a.angle((0, 0), (0, 1), (-1, 0), r=26.0)
    a.label(point(0.98, 0.25 * math.pi), r"\psi", pos="center")
    for ax in (a, b):
        ax.point((0, 0), "C", pos="above right" if ax is a else "below", r=2.0, gap=5)
    a.label((-0.8, -0.45), "W", pos="center")
    a.label((0.55, -0.85), "h", pos="center", color="series1")
    a.label((0, -R), "A", pos="below", color="series2")
    b.label((0.45, 0.72), "W", pos="center")
    b.label((-0.72, 0.68), "h", pos="center", color="series1")
    b.label(R * np.array([math.cos(2 * math.pi / 3), math.sin(2 * math.pi / 3)]), "e(A)", pos="above", color="series2")
