"""G9, Chapter 10, fig:exot-closed. Two bounding manifolds become one closed manifold.

(a) Two pieces W and -W' with the common boundary M. (b) The piece W is closed by a disc. The program checks the number 45 + 36 = 81 of the
manifold W_{2,-1} and that 7 does not divide it.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

k = 3
assert 45 * 1 + 4 * k * k == 81 and 81 % 7 != 0
R, FLAT = 0.62, 0.28
T = np.linspace(-math.pi / 2, math.pi / 2, 41)

ALT = ("Two panels. In the first one a body with one hole and a body with two holes meet in a circle. In the second one a body with one "
       "hole has a round cap at the right.")


def side(length, high, sign):
    """The outline of a piece from the top of the circle at x = 0 around its far end to the bottom of the circle."""
    t = np.linspace(0, 1, 121)
    x = length * np.sin(math.pi * t) ** 0.8
    a = np.cos(math.pi * t)
    y = np.sign(a) * abs(a) ** 0.6 * (R + (high - R) * np.sin(math.pi * t) ** 2 * 1.6)
    return np.stack([sign * x, y], axis=1)


def hole(ax, x, y=0.0, w=0.32):
    t = np.linspace(-1, 1, 31)
    ax.path(np.stack([x + w * t, y + 0.16 * t * t - 0.05], axis=1), width=0.9)
    u = 0.72 * t
    ax.path(np.stack([x + w * u, y - 0.13 * (u * u - 0.52) + 0.03], axis=1), width=0.9)


def circle(ax):
    c = np.stack([FLAT * R * np.cos(T), R * np.sin(T)], axis=1)
    ax.path(c, color=None, closed=True, fill=tint("series1", 0.82))
    ax.path(c, color="series3", width=1.5)
    ax.path(c * [-1, 1], color="series3", width=1.0, dash="dashed")


@figure("g9-exot-closed", size=(FULL, 2.0), panels=2, share=True, ratios=(4.7, 4.0), alt=ALT)
def closed(a, b):
    a.view(-2.3, 2.7, -1.35, 1.35)
    b.view(-2.3, 1.7, -1.35, 1.35)
    for ax in (a, b):
        left = side(1.9, 0.98, -1)
        ax.path(left, color="ink", width=1.1, fill=tint("series1", 0.82))
        hole(ax, -1.1)
    right = side(2.3, 0.98, 1)
    a.path(right, color="ink", width=1.1, fill=tint("series2", 0.82))
    hole(a, 0.85)
    hole(a, 1.65)
    cap = np.stack([0.95 * np.cos(T), R * np.sin(T)], axis=1)
    b.path(cap, color="ink", width=1.1, fill=tint("series2", 0.82))
    circle(a)
    circle(b)
    a.label((-1.5, 0.85), "W", pos="above left", color="series1", gap=3)
    a.label((1.8, 0.85), "-W'", pos="above right", color="series2", gap=3)
    a.label((0, R), "M", pos="above", color="series3", gap=5)
    b.label((-1.5, 0.85), "W", pos="above left", color="series1", gap=3)
    b.label((0.85, 0.35), "D^8", pos="above right", color="series2", gap=3)
    b.label((0, R), "M", pos="above", color="series3", gap=5)
    b.label((-0.3, -1.18), r"45\sigma + p_1^2 = 81", pos="center", size="footnotesize")
