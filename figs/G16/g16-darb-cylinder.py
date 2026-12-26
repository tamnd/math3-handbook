"""G16, Chapter 2, fig:darb-cylinder. The projection of the unit sphere to the unrolled cylinder keeps the area.

(a) The sphere from 25 degrees above the equator, with the visible parts of meridians and parallels. (b) The cylinder,
unrolled, with the longitude to the right and the height up. The program computes the areas of the two regions on the
sphere by the midpoint rule in the longitude and the latitude, and asserts that both are pi/6.
"""

import math

import numpy as np

from mhb.figlib import figure, style

EL = math.radians(25)
VIEW = np.array([math.cos(EL), 0.0, math.sin(EL)])
A = (0.12, 0.12 + math.pi / 3, -0.5, 0.0)            # longitudes and heights of the region near the equator
B = (-1.95, -1.95 + 2 * math.pi / 3, 0.65, 0.9)      # the region near the pole


def space(th, h):
    r = np.sqrt(1 - np.asarray(h, float) ** 2)
    return np.array([r * np.cos(th), r * np.sin(th), h + 0 * r])


def flat(p):
    """The orthogonal projection along VIEW: to the right the direction y, up the direction of the north."""
    return np.array([p[1], -math.sin(EL) * p[0] + math.cos(EL) * p[2]]).T


def border(r, n=60):
    a, b, c, d = r
    s, t = np.linspace(a, b, n), np.linspace(c, d, n)
    th = np.concatenate([s, 0 * t + b, s[::-1], 0 * t + a])
    h = np.concatenate([0 * s + c, t, 0 * s + d, t[::-1]])
    return th, h


for r in (A, B):
    u, v = math.asin(r[2]), math.asin(r[3])
    lat = u + (np.arange(4000) + 0.5) * (v - u) / 4000
    area = (r[1] - r[0]) * float(np.sum(np.cos(lat))) * (v - u) / 4000
    assert math.isclose(area, math.pi / 6, abs_tol=1e-7)
    assert math.isclose((r[1] - r[0]) * (r[3] - r[2]), math.pi / 6, abs_tol=1e-12)
    assert np.min(VIEW @ space(*border(r))) > 0       # the region is on the visible side

ALT = ("Two panels. Left, a sphere with meridians and parallels and two shaded regions, a narrow curved one near the "
       "top and one below the equator. Right, a rectangle with a grid, with the longitude to the right and the height "
       "up, and two shaded rectangles, a long flat one near the upper edge and one below the middle line.")


def visible(p):
    keep = VIEW @ p > 0
    out, run = [], []
    for k, q in zip(keep, flat(p)):
        if k:
            run.append(q)
        elif run:
            out.append(run)
            run = []
    return out + [run]


@figure("g16-darb-cylinder", size=(5.3, 2.0), panels=2, share=False, ratios=(1, 2.1), alt=ALT)
def cylinder(a, b):
    T = np.linspace(-math.pi, math.pi, 241)
    H = np.linspace(-1, 1, 241)
    lines = [space(T, 0 * T + h) for h in (-0.75, -0.5, -0.25, 0.25, 0.5, 0.75)]
    lines += [space(0 * H + th, H) for th in np.arange(-6, 6) * math.pi / 6]
    for p in lines:
        for run in visible(p):
            if len(run) > 1:
                a.path(run, color="muted", width=style.GRID)
    for run in visible(space(T, 0 * T)):
        if len(run) > 1:
            a.path(run, color="ink", width=style.AXIS)
    a.circle((0, 0), 1, color="ink", width=style.VECTOR)
    for r, col in ((A, "series1"), (B, "series2")):
        a.region(flat(space(*border(r))), color=col, k=0.7, edge=col, width=1.1)
        b.region(np.array(border(r)).T, color=col, k=0.7, edge=col, width=1.1)
    b.view(-math.pi - 0.75, math.pi + 0.55, -1.42, 1.35)
    for th in np.arange(-5, 6) * math.pi / 6:
        b.path([(th, -1), (th, 1)], color="muted", width=style.GRID)
    for h in (-0.75, -0.5, -0.25, 0.25, 0.5, 0.75):
        b.path([(-math.pi, h), (math.pi, h)], color="muted", width=style.GRID)
    b.path([(-math.pi, 0), (math.pi, 0)], color="ink", width=style.AXIS)
    b.polygon([(-math.pi, -1), (math.pi, -1), (math.pi, 1), (-math.pi, 1)], width=style.VECTOR)
    for th, t, pos in ((-math.pi, r"-\pi", "below right"), (0, "0", "below"), (math.pi, r"\pi", "below")):
        b.label((th, -1), t, pos=pos, size="footnotesize")
    for h in (-1, 0, 1):
        b.label((-math.pi, h), str(h), pos="left", size="footnotesize")
    b.label((math.pi / 2, -1), r"\theta", pos="below")
    b.label((-math.pi, 0.5), "h", pos="left")
