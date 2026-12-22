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


T, N = 2 * math.pi, 72
cyl, moeb = band(0), band(1)
assert np.linalg.norm(cyl(T, Y) - cyl(0, Y)) < 1e-12
assert np.linalg.norm(moeb(T, Y) - moeb(0, -Y)) < 1e-12
ALT = ("Two panels. On the left, a cylinder with a closed curve that goes around it at one height. On the right, a "
       "Moebius band with a curve that starts at the height 0.6 on a marked segment, goes once around the band, and "
       "comes back to the segment at the height -0.6.")


def on_band(s, x, y, **style):
    """The curve at the height y, each piece drawn after the faces of the band around it."""
    h = T / N
    for k in range(2 * N):
        a, b = x(k * h / 2, y), x((k + 1) * h / 2, y)
        near = [s.depth(x((k // 2 + i + 0.5) * h, y + j / 3)) for i in (-1, 0, 1) for j in (-1, 0, 1)]
        s.items.append((max(near) + 1e-3, "path", ([a, b], style)))


def picture(ax, x, ends):
    s = Scene(ax)
    s.surface(grid(x, 0, T, -1, 1, N, 6), color="light", width=0.05, k=(0.3, 0.9))
    on_band(s, x, 0, color="muted", width=0.5)
    on_band(s, x, Y, color="accent", width=1.4)
    s.draw()
    ax.segment(x(0, -1), x(0, 1), color="ink", width=1.1)
    for y, name, pos in ends:
        ax.point(x(0, y), name, pos=pos, size="footnotesize", r=1.7, halo=True)


@figure("g8-lcc-flat-bundle", size=(FULL, 2.0), panels=2, share=True, view=(-28, 28), alt=ALT)
def bundles(a, b):
    picture(a, cyl, [(Y, "0.6", "above right")])
    a.caption = r"$\rho(1) = 1$"
    picture(b, moeb, [(Y, "0.6", "left"), (-Y, "-0.6", "right")])
    b.caption = r"$\rho(1) = -1$"
