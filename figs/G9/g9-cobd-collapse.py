"""G9, Chapter 8, fig:cobd-collapse. The construction of Pontryagin and Thom for a circle M in S^2.

On the left M is a circle on the sphere and its tube is a band, with normal segments. On the right is the part of the Thom space that
lies over the image of M: the zero section, the lines nu_x, and the point at infinity, which is drawn twice, at the top and at the bottom.
The program checks that the segments are orthogonal to M, and that v / (1 - v^2) maps the open segment onto the line and grows.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.space import Camera

TAU = 2 * math.pi
CAM = Camera(-90, 20)
LAT, HALF = 12.0, 20.0                     # the latitude of M and half the width of its tube, in degrees


def at(lat, lon):
    a, b = math.radians(lat), math.radians(lon)
    return np.array([math.cos(a) * math.cos(b), math.cos(a) * math.sin(b), math.sin(a)])


for lon in range(0, 360, 30):
    along = at(LAT, lon + 0.01) - at(LAT, lon - 0.01)
    across = at(LAT + 0.01, lon) - at(LAT - 0.01, lon)
    assert np.allclose(along @ across, 0, atol=1e-12)
V = np.linspace(-0.999, 0.999, 201)
W = V / (1 - V ** 2)
assert np.all(np.diff(W) > 0) and W[-1] > 400 and np.allclose(W, -W[::-1])
G = 2.0                                    # the page shows the line through v -> 2 v / (1 + v^2), again on (-1, 1)

ALT = ("On the left, a sphere with a circle M, a shaded band around it and short segments across the band. An arrow c_M leads to the right, to a "
       "shape with a horizontal circle Gr, on which vertical lines stand; all lines come together at a point infinity at the top and at the "
       "bottom.")


def split(ax, pts, color, width, dx, thin=0.5):
    """A curve on the unit sphere: the front part solid, the back part dashed."""
    pts = np.asarray(pts)
    front = pts @ CAM.eye >= -1e-9
    q = CAM.project(pts) + (dx, 0)
    k = next((i for i in range(1, len(pts)) if front[i] != front[i - 1]), 0)
    order = list(range(k, len(pts))) + list(range(1, k + 1)) if np.allclose(pts[0], pts[-1]) else list(range(len(pts)))
    run = [order[0]]
    for i in order[1:] + [None]:
        if i is not None and front[i] == front[run[-1]]:
            run.append(i)
            continue
        if len(run) > 1:
            f = front[run[0]]
            ax.path(q[run], color=color, width=width if f else thin, dash="solid" if f else "dashed")
        run = [i]


@figure("g9-cobd-collapse", size=(FULL, 2.0), alt=ALT)
def collapse(a):
    lon = np.linspace(-180, 180, 121)
    a.circle((0, 0), 1.0, color="muted", width=0.9)
    # the front of the band: between the two boundary circles
    up = np.array([at(LAT + HALF, t) for t in lon])
    lo = np.array([at(LAT - HALF, t) for t in lon])
    fu, fl = [p for p in up if p @ CAM.eye >= 0], [p for p in lo if p @ CAM.eye >= 0]
    qu, ql = CAM.project(np.array(fu)), CAM.project(np.array(fl))
    rim = lambda p, q, n=12: [np.array([math.cos(t), math.sin(t)]) for t in np.linspace(math.atan2(p[1], p[0]), math.atan2(q[1], q[0]), n)]
    qu, ql = qu[np.argsort(qu[:, 0])], ql[np.argsort(ql[:, 0])]
    left = [(-x, y) for x, y in rim((-ql[0][0], ql[0][1]), (-qu[0][0], qu[0][1]))]
    a.path([*left, *qu, *rim(qu[-1], ql[-1]), *ql[::-1]], color=None, closed=True, fill="series2!20!white")
    split(a, up, "series2", 0.7, 0)
    split(a, lo, "series2", 0.7, 0)
    for t in range(-165, 180, 30):
        seg = [at(LAT + h, t) for h in np.linspace(-HALF, HALF, 9)]
        if seg[4] @ CAM.eye > 0:
            split(a, seg, "ink", 0.7, 0)
    split(a, [at(LAT, t) for t in lon], "series1", 1.4, 0, 0.7)
    a.label(CAM.project(at(LAT, -180)), "M", pos="left", color="series1", gap=5)
    a.label((0, -1), "S^2", pos="below", color="ink", gap=4)
    a.arrow((1.35, 0), (2.15, 0), color="ink", width=0.9)
    a.label((1.75, 0), "c_M", pos="above", gap=3)

    dx = 3.6
    side = 1.0
    c = dx
    height = 1.0
    # the shape: over the angle t of the circle Gr the line is the meridian t of the sphere
    a.circle((c, 0), side, color=None, fill="series2!20!white")
    a.circle((c, 0), side, color="series2", width=0.7)
    for t in range(-165, 180, 30):
        seg = [at(math.degrees(math.asin(math.tanh(h))), t) for h in np.linspace(-4.5, 4.5, 121)]
        seg = [at(-90, t), *seg, at(90, t)]
        if at(0, t) @ CAM.eye > 0:
            split(a, seg, "ink", 0.7, dx)
    split(a, [at(0, t) for t in lon], "series1", 1.4, dx, 0.7)
    for s, pos in ((1, "above"), (-1, "below")):
        pole = CAM.project(np.array([0, 0, s * height])) + (dx, 0)
        a.point(pole, r=2.0)
        a.label((dx, s * 1.0), r"\infty", pos=pos, gap=4)
    a.label((dx - side, 0), r"\mathrm{Gr}", pos="left", color="series1", gap=5)
    a.label(CAM.project(at(28, -90)) + (dx, 0), r"\nu_x", pos="center")
