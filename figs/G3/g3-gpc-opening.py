"""G3, Chapter 2, fig:gpc-opening.

Three closed curves: the ellipse (1.5 cos t, sin t), the figure eight (sin t, sin t cos t) and the limacon
(1/2 + cos t)(cos t, sin t), each with its unit tangent at eight equally spaced parameters. Below each curve the same
eight tangents start at one point, with lengths that grow with t, and a light spiral joins the tips of all the
tangents, so that the number of turns of the tangent can be read off.

The method: the program computes the rotation index of each curve from 4000 sampled tangents (the turning angles
of alg:gpc-rotation-index) and checks the values 1, 0 and 2.
"""

import math

import numpy as np

from g3kit import rotation_index
from mhb.figlib import FULL, figure


def ellipse(t):
    return np.array([1.5 * math.cos(t), math.sin(t)])


def eight(t):
    return np.array([math.sin(t), math.sin(t) * math.cos(t)])


def limacon(t):
    return (0.5 + math.cos(t)) * np.array([math.cos(t), math.sin(t)])


CURVES = ((ellipse, 1, 1.0, 0.0), (eight, 0, 1.4, 0.0), (limacon, 2, 1.15, -0.8))  # curve, index, scale, shift
for g, n, _, _ in CURVES:
    assert abs(rotation_index(g, 0, 2 * math.pi) - n) < 1e-9


def unit_tangent(g, t, h=1e-6):
    v = (g(t + h) - g(t - h)) / (2 * h)
    return v / np.linalg.norm(v)


MARKS = [2 * math.pi * k / 8 + 0.2 for k in range(8)]
ALT = ("Three panels. Each shows a closed curve with eight short tangent arrows, and below it the same arrows drawn "
       "from one point with growing lengths, joined by a light spiral. For the ellipse the spiral turns once. "
       "For the figure eight it turns back and forth and ends where it started. For the limacon, a curve with an "
       "inner loop, it turns twice.")


@figure("g3-gpc-opening", size=(FULL, 3.0), panels=3, share=False, alt=ALT)
def opening(*panels):
    for ax, (g, n, sc, dx) in zip(panels, CURVES):
        ax.view(-2.0, 2.0, -4.3, 1.4)
        ts = np.linspace(0, 2 * math.pi, 400)
        ax.path([sc * g(t) + (dx, 0) for t in ts], color="ink", width=1.1, closed=True)
        for t in MARKS:
            p = sc * g(t) + (dx, 0)
            ax.arrow(p, p + 0.45 * unit_tangent(g, t), color="accent", width=0.8)
        c = np.array([0.0, -2.55])
        ax.path([c + (0.3 + 0.9 * t / (2 * math.pi)) * unit_tangent(g, t) for t in ts], color="light", width=0.8)
        for t in MARKS:
            ax.arrow(c, c + (0.3 + 0.9 * t / (2 * math.pi)) * unit_tangent(g, t), color="accent", width=0.7)
        ax.point(c, r=1.2)
        ax.label((0, -3.8), rf"\text{{index }} {n}", pos="below", size="footnotesize")
