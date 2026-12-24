"""N20, Chapter 7, fig:isop-wulff. Three weights on the circle, drawn as polar curves, and their Wulff shapes.

W is the set of all x with x . v < f(v) for all unit vectors v. In the direction s its radius is the minimum of f(t) / cos(s - t). The
program compares the shapes of (a) and (b) with a square and a square on its corner, and checks for (c) that the support function of W
is smaller than f in the directions of the axes.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

F = (lambda t: np.abs(np.cos(t)) + np.abs(np.sin(t)), lambda t: np.maximum(np.abs(np.cos(t)), np.abs(np.sin(t))),
     lambda t: 1 + 0.3 * np.cos(4 * t))
T = np.linspace(0, 2 * math.pi, 7201)[:-1]


def radius(f, s):
    c = np.cos(s - T)
    good = c > 1e-6
    return (f(T[good]) / c[good]).min()


def polar(r, s):
    return np.stack([r * np.cos(s), r * np.sin(s)], axis=1)


S = np.linspace(0, 2 * math.pi, 361)[:-1]
SHAPES = [polar(np.array([radius(f, s) for s in S]), S) for f in F]
assert np.abs(np.abs(SHAPES[0]).max(axis=1) - 1).max() < 1e-5
assert np.abs(np.abs(SHAPES[1]).sum(axis=1) - 1).max() < 1e-5
corner = radius(F[2], 0.0)
assert abs(corner - SHAPES[2][:, 0].max()) < 1e-9 and abs(corner - 0.933) < 1e-3 < 1.3 - corner
assert abs(radius(F[2], math.pi / 4) - 0.7) < 1e-9
ALT = ("Three pictures with an outer curve and a shaded shape inside. In (a) the outer curve consists of four arcs "
       "that meet at the middle of each side of the shape and pass through its corners. The shape is a square with "
       "horizontal and vertical sides. In (b) the outer curve has four lobes on the axes, and the shape is a square "
       "on its corner. In (c) the outer curve has four long lobes on the axes. The shape is like a square on its "
       "corner with slightly bent sides, and its corners end inside the lobes.")


@figure("n20-isop-wulff", size=(FULL * 0.95, 1.75), panels=3, share=True, alt=ALT)
def draw(*axes):
    for a, f, w in zip(axes, F, SHAPES):
        a.path(w, closed=True, color="accent", width=1.0, fill=tint("accent", 0.75), layer=1)
        a.path(polar(f(S), S), closed=True, color="ink", width=0.8)
        a.point((0, 0), color="ink", r=1.4)
