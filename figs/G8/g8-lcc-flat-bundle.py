"""G8, Chapter 2, fig:lcc-flat-bundle.

The two flat real line bundles with a metric over the circle, drawn as bands. Left: the cylinder, rho(1) = 1, with the
fibre over theta along the axis, and the parallel section of the height 0.6. Right: the Moebius band, rho(1) = -1, where
the fibre turns by the angle theta/2: the direction cos(theta/2) e_z + sin(theta/2) e_r. The parallel section starts at
the height 0.6 in the fibre over theta = 0 and comes back at the height -0.6.

The program checks the end points: the section ends at 0.6 times the end direction, which is minus the first one.
"""

import math

import numpy as np

from g8lcckit import Scene, grid
from mhb.figlib import FULL, figure

R, W, Y = 1.35, 0.6, 0.6


def band(turns):
    def x(t, y):
        r = np.array([math.cos(t), math.sin(t), 0.0])
        d = math.cos(turns * t / 2) * np.array([0, 0, 1.0]) + math.sin(turns * t / 2) * r
        return R * r + W * y * d
    return x


T = 2 * math.pi
cyl, moeb = band(0), band(1)
assert np.linalg.norm(cyl(T, Y) - cyl(0, Y)) < 1e-12
assert np.linalg.norm(moeb(T, Y) - moeb(0, -Y)) < 1e-12
ALT = ("Two panels. On the left, a cylinder with a closed curve that goes around it at one height. On the right, a "
       "Moebius band with a curve that starts at the height 0.6 on a marked segment, goes once around the band, and "
       "comes back to the segment at the height -0.6.")


def picture(ax, x, ends):
    s = Scene(ax)
    s.surface(grid(x, 0, T, -1, 1, 72, 6), color="light", width=0.05, k=(0.3, 0.9))
    s.curve([x(t, Y) for t in np.linspace(0, T, 145)], bias=0.06, color="accent", width=1.4)
    s.curve([x(t, 0) for t in np.linspace(0, T, 145)], bias=0.05, color="muted", width=0.5)
    s.draw()
    ax.segment(x(0, -1), x(0, 1), color="ink", width=1.1)
    for y, name in ends:
        ax.point(x(0, y), name, pos="right", size="footnotesize", r=1.7, halo=True)


@figure("g8-lcc-flat-bundle", size=(FULL, 2.0), panels=2, share=True, view=(-28, 28), alt=ALT)
def bundles(a, b):
    picture(a, cyl, [(Y, "0.6")])
    a.caption = r"$\rho(1) = 1$"
    picture(b, moeb, [(Y, "0.6"), (-Y, "-0.6")])
    b.caption = r"$\rho(1) = -1$"
