"""G9, Chapter 7, fig:hndl-order. A strip h' that is glued with one end to a strip h comes down to the disc.

The strip h is the half ring 0.55 <= r <= 0.95 over the edge y = 0 of the disc. Its cocore is the segment at 90 degrees, with the
two points of the belt sphere. One end of h' lies on the outer edge of h, around the angle a, or on the edge of the disc. The
program checks that the end of h' stays away from the belt sphere and that the edges of h' meet each other nowhere.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

R0, R1, HALF = 0.55, 0.95, 0.17
FOOT = 2.3                                                     # the other foot of h' on the disc

ALT = ("Three panels. Each shows a disc with a strip h bent like an arch over its edge. In the first a second strip h' runs from "
       "the outer side of h, near its top, down to the disc. In the second its end on h has moved down along the side of h. In "
       "the third both ends of h' are on the disc, beside h.")


def spine(p, n, q, pull):
    """The curve from p with the direction n to q, where it arrives from above."""
    s = np.linspace(0, 1, 61)[:, None]
    p, n, q = (np.asarray(x, float) for x in (p, n, q))
    c1, c2 = p + pull * n, q + pull * np.array([0, 1.0])
    x = (1 - s) ** 3 * p + 3 * s * (1 - s) ** 2 * c1 + 3 * s * s * (1 - s) * c2 + s ** 3 * q
    d = 3 * (1 - s) ** 2 * (c1 - p) + 6 * s * (1 - s) * (c2 - c1) + 3 * s * s * (q - c2)
    d /= np.linalg.norm(d, axis=1)[:, None]
    return x, np.stack([-d[:, 1], d[:, 0]], axis=1)


def second(angle):
    """The two edges of h'. The angle None puts both feet on the disc."""
    if angle is None:
        x, n = spine((1.4, 0), (0, 1), (FOOT, 0), 0.75)
        return x + HALF * n, x - HALF * n
    a = math.radians(angle)
    e = np.array([math.cos(a), math.sin(a)])
    x, n = spine(R1 * e, e, (FOOT, 0), 0.62)
    up, low = x + HALF * n, x - HALF * n
    w = math.asin(HALF / R1)
    for c, b in ((up, a + w), (low, a - w)):                   # the ends lie on the edge of h
        k = np.linspace(1, 0, 61)[:, None] ** 4
        c += k * (R1 * np.array([math.cos(b), math.sin(b)]) - c[0])
        assert np.allclose(np.hypot(*c[0]), R1)
    assert angle + math.degrees(w) < 80                        # away from the belt sphere at 90 degrees
    return up, low


for angle in (58, 24, None):
    u, l = second(angle)
    assert min(np.linalg.norm(p - l, axis=1).min() for p in u) > 1.2 * HALF


def draw(ax, angle):
    ax.view(-1.35, 2.75, -0.62, 1.78)
    ax.region([(-1.35, 0), (2.75, 0), (2.75, -0.62), (-1.35, -0.62)], color="muted", k=0.84)
    ax.segment((-1.35, 0), (2.75, 0), color="muted", width=1.0)
    t = np.radians(np.linspace(0, 180, 91))
    ring = lambda r: np.stack([r * np.cos(t), r * np.sin(t)], axis=1)
    ax.region(np.concatenate([ring(R0), ring(R1)[::-1]]), color="series1", k=0.76)
    up, low = second(angle)
    ax.region(np.concatenate([up, low[::-1]]), color="series2", k=0.72)
    for r in (R0, R1):
        ax.path(ring(r), color="series1", width=1.1)
    for c in (up, low):
        ax.path(c, color="series2", width=1.1)
    ends = (up[0], low[0])
    if angle is None:
        ax.segment(*ends, color="series2", width=2.0)
    else:
        arc = [math.atan2(p[1], p[0]) for p in ends]
        ax.path([(R1 * math.cos(x), R1 * math.sin(x)) for x in np.linspace(*arc, 15)], color="series2", width=2.0)
    ax.segment((0, R0), (0, R1), color="ink", width=0.7, dash="dashed")
    for r in (R0, R1):
        ax.point((0, r), color="ink", r=2.0)
    ax.label((-0.75 * math.cos(0.75), 0.75 * math.sin(0.75)), "h", pos="center", color="series1")
    ax.label(up[36], "h'", pos="above right", color="series2", gap=3)
    ax.label((0.0, -0.32), "D", pos="center")


@figure("g9-hndl-order", size=(FULL, 1.25), panels=3, share=True, alt=ALT)
def order(a, b, c):
    for ax, angle in ((a, 58), (b, 24), (c, None)):
        draw(ax, angle)
