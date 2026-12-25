"""N20, Chapter 9, fig:fefl-slices. A curve with its slices over two places, and the slices applied to a bump.

The curve is (t^3 - t, 0.8 t). Over a place between the two folds it has three points, with the signs +, -, +. The program solves for
these points and checks that the variation of the function in (b) is at most the length of the curve in the bump, times the slope.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

END = 1.48
t = np.linspace(-END, END, 1481)
CURVE = np.stack([t**3 - t, 0.8 * t], axis=1)
FOLD = 2 / (3 * math.sqrt(3))
MARK = np.array([0.0, 0.8])
RADIUS = 0.62


def points(y):
    roots = np.roots([1, 0, -1, -y])
    s = np.sort(roots[np.abs(roots.imag) < 1e-9].real)
    s = s[np.abs(s) <= END]
    return s, np.sign(3 * s**2 - 1)


def bump(p):
    return np.maximum(0, 1 - np.hypot(*(p - MARK).T) / RADIUS)


def value(y):
    s, sign = points(y)
    return float((sign * bump(np.stack([s**3 - s, 0.8 * s], axis=1))).sum())


assert list(points(0.0)[1]) == [1, -1, 1] and np.allclose(points(0.0)[0], [-1, 0, 1]) and list(points(1.1)[1]) == [1]
Y = np.concatenate([np.linspace(-1.7, -FOLD - 1e-6, 120), -FOLD + np.linspace(0.001, math.sqrt(2 * FOLD - 1e-6), 200) ** 2,
                    np.linspace(FOLD + 1e-6, 1.7, 120)])
G = np.array([value(y) for y in Y])
mid = (CURVE[1:] + CURVE[:-1]) / 2
inside = np.hypot(*(mid - MARK).T) < RADIUS
assert np.abs(np.diff(G)).sum() <= np.hypot(*np.diff(CURVE, axis=0)[inside].T).sum() / RADIUS + 1e-6
assert np.isclose(value(0.0), 1.0, atol=1e-9)
ALT = ("Two panels. (a) A curve that runs to the right, turns back, and runs to the right again. Below it is a horizontal axis. "
       "Over the place y prime it has three points with the signs plus, minus and plus, and over the place y one point with the "
       "sign plus. A shaded disc is drawn around the highest of the three points. (b) A graph that is zero, rises steeply to the "
       "height one at y prime, and falls to zero again.")


@figure("n20-fefl-slices", size=(FULL * 0.95, 2.5), panels=2, share=False, ratios=[1, 1], alt=ALT)
def draw(one, two):
    disc = MARK + RADIUS * np.stack([np.cos(np.linspace(0, 2 * math.pi, 120)), np.sin(np.linspace(0, 2 * math.pi, 120))], axis=1)
    one.region(disc, color="series1", k=0.88, edge="muted", width=0.5)
    one.arrow((-1.9, -1.55), (2.0, -1.55), color="ink", width=0.7)
    one.path(CURVE[::8], color="series1", width=1.5)
    for k in (150, 740, 1330):
        one.arrow(CURVE[k], CURVE[k + 6], color="series1", width=1.5)
    for y, name, top in ((0.0, "y'", 0.8), (1.1, "y", 0.8 * points(1.1)[0][-1])):
        one.segment((y, -1.55), (y, top), color="muted", width=0.6, dash="dashed")
        one.label((y, -1.55), name, pos="below", gap=4)
        for s, sign in zip(*points(y)):
            p = (y, 0.8 * s)
            color = "series2" if np.allclose(p, MARK) else "ink"
            one.point(p, color=color, r=2.0)
            one.label(p, "+" if sign > 0 else "-", pos="above left" if sign > 0 else "below left", color=color, gap=4)
    two.axes(-1.7, 1.7, 0, 1.5, xlabel="", ylabel=r"T_y(\varphi)", xticks=(0,), xticklabels=("y'",), yticks=(),
             over=0.25, zero="", origin=(-1.7, 0))
    two.path(np.stack([Y, 1.5 * G], axis=1), color="series1", width=1.4)
    two.segment((0, 0), (0, 1.5), color="muted", width=0.6, dash="dashed")
    two.point((0, 1.5), color="series2", r=1.8)
    two.label((0, 1.5), "1", pos="above right", color="series2", gap=3)
