"""A10, Chapter 10, fig:grss-fibers. The height function from a sphere to an interval, with its fibers and two sheaves."""

from math import cos, pi, sin, sqrt

from mhb.figlib import FULL, figure

HEIGHTS = (-1.0, -0.6, 0.0, 0.6, 1.0)
RADIUS = [sqrt(max(0.0, 1 - h * h)) for h in HEIGHTS]
ZERO = [r > 0 for r in RADIUS]
assert ZERO == [False, True, True, True, False]

ALT = ("At the top a sphere, drawn as a circle, with three vertical ellipses as fibers and two dots at its left and right ends. "
       "Dashed lines lead down to a horizontal line segment with five points, from minus 1 to 1. Below the points are two "
       "rows. The row of the direct image of Z has the group Z at all five points. The row of its first derived sheaf has "
       "0 at the two end points and Z at the three inner points.")
R = 1.5


@figure("a10-grss-fibers", size=(FULL, 3.2), alt=ALT)
def fibers(c):
    top, line = 0.0, -2.3
    c.circle((0, top), R, width=0.9)
    for h, r in zip(HEIGHTS, RADIUS):
        x, y = R * 1.0 * h, R * r
        c.segment((x, top - y - 0.12), (x, line + 0.12), color="muted", width=0.6, dash="dashed")
        if r:
            for s0, dash in ((-pi / 2, "solid"), (pi / 2, "dashed")):
                pts = [(x + 0.22 * y * cos(s0 + pi * k / 30), top + y * sin(s0 + pi * k / 30)) for k in range(31)]
                c.path(pts, color="accent", width=1.1, dash=dash)
        else:
            c.point((x, top), r=2.6, color="accent")
        c.point((x, line), r=2.0)
        c.label((x, line - 0.75), r"\mathbb{Z}", pos="center", size="small")
        c.label((x, line - 1.4), r"\mathbb{Z}" if r else "0", pos="center", size="small", color="accent" if r else "muted")
    c.segment((-R, line), (R, line), width=1.1)
    c.label((R + 0.35, top), "S^2", pos="right")
    c.label((R + 0.35, line), "Y = [-1, 1]", pos="right")
    c.label((0.12, (top - R + line) / 2 - 0.02), "f", pos="right", size="small", halo=True)
    c.label((-R - 0.6, line - 0.75), r"f_\ast\mathbb{Z}", pos="left", size="small")
    c.label((-R - 0.6, line - 1.4), r"R^1f_\ast\mathbb{Z}", pos="left", size="small")
