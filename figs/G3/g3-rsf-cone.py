"""G3, Chapter 3, fig:rsf-cone.

Left: the double cone x^2 + y^2 = z^2 for |z| <= 1, and the vertical line through (eps, 0, 0) with its two points
(eps, 0, +-eps) on the cone. Right: the section y = 0, the lines z = +-x, with the vertical pair (eps, +-eps), which
have the same x, and the horizontal pair (+-eps, eps), which have the same z.

The method: the cone is drawn as shaded quads of (v cos u, v sin u, v) for 0 < |v| <= 1. The program checks that the
four marked points lie on the cone and that each pair shares the two coordinates named above.
"""

import math

import numpy as np

from g3kit import Scene, grid
from mhb.figlib import FULL, figure

EPS = 0.4


def cone(u, v):
    return np.array([v * math.cos(u), v * math.sin(u), v])


PTS = [np.array([EPS, 0, EPS]), np.array([EPS, 0, -EPS]), np.array([-EPS, 0, EPS])]
for p in PTS:
    assert abs(p[0] ** 2 + p[1] ** 2 - p[2] ** 2) < 1e-15
assert PTS[0][0] == PTS[1][0] and PTS[0][1] == PTS[1][1] and PTS[0][2] != PTS[1][2]
assert PTS[0][1] == PTS[2][1] and PTS[0][2] == PTS[2][2] and PTS[0][0] != PTS[2][0]
ALT = ("Two panels. Left: a double cone, two shaded funnels meeting at a point, with a vertical line just beside the "
       "vertex that meets the upper and the lower funnel in two marked points. Right: two crossing lines z = x and "
       "z = -x, a dashed vertical line meeting them in two marked points, and a dashed horizontal line meeting them in "
       "two marked points.")


@figure("g3-rsf-cone", size=(FULL, 2.3), panels=2, ratios=(1, 1), share=False, view=(-60, 15), alt=ALT)
def conefig(a, b):
    s = Scene(a)
    for lo, hi in ((-1, -0.02), (0.02, 1)):
        s.surface(grid(cone, 0, 2 * math.pi, lo, hi, 36, 10), color="accent", edge="accent", width=0.06,
                  k=(0.3, 0.85), opacity=0.8)
    s.curve([np.array([EPS, 0, z]) for z in np.linspace(-1.25, 1.25, 30)], color="ink", width=0.7, bias=0.3,
            dash="dashed")
    s.dot(PTS[0], r=0.03, bias=0.4)
    s.dot(PTS[1], r=0.03, bias=0.4)
    s.draw()
    a.label(PTS[0], r"(\varepsilon, 0, \varepsilon)", pos="right", gap=6)
    a.label(PTS[1], r"(\varepsilon, 0, -\varepsilon)", pos="above right")
    b.axes(-1.1, 1.1, -1.1, 1.1, xlabel="x", ylabel="z", xticks=(), yticks=(), halo=True)
    b.segment((-1, -1), (1, 1), color="accent", width=1.2)
    b.segment((-1, 1), (1, -1), color="accent", width=1.2)
    b.segment((EPS, -1.0), (EPS, 1.0), color="ink", width=0.6, dash="dashed")
    b.segment((-1.0, EPS), (1.0, EPS), color="ink", width=0.6, dash="dashed")
    b.point((EPS, EPS), r=1.6)
    b.point((EPS, -EPS), r"(\varepsilon, -\varepsilon)", pos="right", r=1.6)
    b.point((-EPS, EPS), r"(-\varepsilon, \varepsilon)", pos="below left", r=1.6)
    b.label((EPS, EPS), r"(\varepsilon, \varepsilon)", pos="below right")
