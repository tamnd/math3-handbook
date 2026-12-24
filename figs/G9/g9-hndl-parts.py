"""G9, Chapter 7, fig:hndl-parts. The parts of a 1-handle and of a 2-handle in dimension 3.

The handle D^k x D^(3-k) has the core D^k x 0, the cocore 0 x D^(3-k), the attaching sphere S^(k-1) x 0 and the belt sphere
0 x S^(2-k). (a) k = 1, with the first coordinate along the beam. (b) k = 2, with the last coordinate across the plate. The
program checks that core and cocore meet in the centre only.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera
from mhb.figlib.tikz import tint

TAU = 2 * math.pi
CAM = Camera(-62, 24)


def ring(centre, u, v, n=97):
    t = np.linspace(0, TAU, n)[:, None]
    return np.array(centre, float) + np.cos(t) * np.array(u, float) + np.sin(t) * np.array(v, float)


R1, L1 = 0.55, 1.15                                            # the beam: radius and half of the length
R2, L2 = 1.2, 0.36                                             # the plate
CORE1 = np.array([(-L1, 0, 0), (L1, 0, 0)], float)
CO1 = ring((0, 0, 0), (0, R1, 0), (0, 0, R1))
CORE2 = ring((0, 0, 0), (R2, 0, 0), (0, R2, 0))
CO2 = np.array([(0, 0, -L2), (0, 0, L2)], float)
assert np.allclose(CO1[:, 0], 0) and np.allclose(CORE2[:, 2], 0)          # the discs lie in planes across the segments

ALT = ("Two panels. On the left, a horizontal beam. A line along its axis is the core, a disc across its middle is the cocore, the "
       "two end points of the line are the attaching sphere, and the circle around the disc is the belt sphere. On the right, a "
       "round plate. The disc in its middle layer is the core with the attaching sphere as its edge, and a short vertical line "
       "with two end points is the cocore with the belt sphere.")


def halves(c, normal):
    """The visible and the hidden part of a circle on the side of a cylinder: the outward normal faces the eye or not."""
    front = normal @ CAM.eye > 0
    k = int(np.argmax(front & ~np.roll(front, 1)))
    c, front = np.roll(c[:-1], -k, axis=0), np.roll(front[:-1], -k)
    m = int(front.sum())
    return c[:m + 1], np.concatenate([c[m:], c[:1]])


def body(ax, lower, upper, normals):
    """The outline of the cylinder: a light fill, the two rims, and the two lines at the side."""
    ax.camera = CAM
    side = normals @ CAM.eye
    for i in range(len(lower) - 1):
        ax.path([lower[i], lower[i + 1], upper[i + 1], upper[i]], color=tint("muted", 0.9), width=0.2, closed=True,
                fill=tint("muted", 0.9))
    for c in (lower, upper):
        ax.path(c, color=tint("muted", 0.9), width=0.2, closed=True, fill=tint("muted", 0.9))
    for i in np.nonzero(side[:-1] * side[1:] < 0)[0]:
        ax.segment(lower[i], upper[i], color="muted", width=0.8)


def label(ax, p, q, words, pos, colour):
    ax.segment(ax.P(p), ax.P(p) + np.array(q), color="muted", width=0.4)
    ax.text(ax.P(p) + np.array(q), words, pos=pos, color=colour)


@figure("g9-hndl-parts", size=(FULL * 0.98, 2.15), panels=2, share=True, alt=ALT)
def parts(a, b):
    n1 = ring((0, 0, 0), (0, 1, 0), (0, 0, 1))
    lo, hi = CO1 - (L1, 0, 0), CO1 + (L1, 0, 0)
    body(a, lo, hi, n1)
    a.path(hi, color="muted", width=0.8)                       # this end faces the eye
    front, back = halves(lo, n1)
    a.path(front, color="muted", width=0.8)
    a.path(back, color="muted", width=0.5, dash="dashed")
    a.path(CO1, color=None, closed=True, fill=tint("series2", 0.72))
    a.path(CORE1, color="series1", width=1.6)
    front, back = halves(CO1, n1)
    a.path(front, color="series2", width=1.7)
    a.path(back, color="series2", width=0.9, dash="dashed")
    for p in CORE1:
        a.point(p, color="series1", r=2.8)

    n2 = ring((0, 0, 0), (1, 0, 0), (0, 1, 0))
    lo, hi = CORE2 - (0, 0, L2), CORE2 + (0, 0, L2)
    body(b, lo, hi, n2)
    b.path(hi, color="muted", width=0.8)
    front, back = halves(lo, n2)
    b.path(front, color="muted", width=0.8)
    b.path(back, color="muted", width=0.5, dash="dashed")
    b.path(CORE2, color=None, closed=True, fill=tint("series1", 0.78))
    b.path(CO2, color="series2", width=1.6)
    front, back = halves(CORE2, n2)
    b.path(front, color="series1", width=1.7)
    b.path(back, color="series1", width=0.9, dash="dashed")
    for p in CO2:
        b.point(p, color="series2", r=2.8)

    label(a, (0, 0, R1), (0.0, 0.34), "belt sphere", "above", "series2")
    label(a, (0, 0.28, -0.25), (-0.12, -0.78), "cocore", "below", "series2")
    label(a, (L1, 0, 0), (0.3, -0.72), "attaching sphere", "below", "series1")
    label(a, (-0.72 * L1, 0, 0), (-0.05, 0.86), "core", "above", "series1")
    label(b, (0, 0, L2), (0.0, 0.62), "belt sphere", "above", "series2")
    label(b, (0, 0, -0.62 * L2), (0.5, -0.85), "cocore", "below", "series2")
    label(b, (R2 * math.cos(-2.2), R2 * math.sin(-2.2), 0), (-0.2, -0.62), "attaching sphere", "below", "series1")
    label(b, (-0.62 * R2, 0.35, 0), (-0.25, 0.75), "core", "above", "series1")
