"""G3, Chapter 2, fig:gpc-rotation.

Four closed curves with their rotation indices: the figure eight (sin t, sin t cos t) with index 0; the simple curve
r = 1 + 0.3 cos 3t in polar coordinates, which is not convex, with index 1; the limacon (1/2 + cos t)(cos t, sin t)
with index 2; and e^{-it} + 0.4 e^{2it} in complex notation, which runs clockwise, with index -1. Arrows mark the
direction of the parameter.

The method: the program computes each index from 4000 sampled tangents (alg:gpc-rotation-index), and checks that the
signed curvature of the second curve changes sign while r > 0, so that the curve is simple and not convex.
"""

import math

import numpy as np

from g3kit import plane_kappa, rotation_index
from mhb.figlib import FULL, figure


def eight(t):
    return np.array([math.sin(t), math.sin(t) * math.cos(t)])


def dented(t):
    return (1 + 0.3 * math.cos(3 * t)) * np.array([math.cos(t), math.sin(t)])


def limacon(t):
    return (0.5 + math.cos(t)) * np.array([math.cos(t), math.sin(t)])


def backwards(t):
    return np.array([math.cos(t) + 0.4 * math.cos(2 * t), -math.sin(t) + 0.4 * math.sin(2 * t)])


CURVES = ((eight, 0, 1.3, (0, 0)), (dented, 1, 1.0, (0, 0)), (limacon, 2, 1.1, (-0.8, 0)),
          (backwards, -1, 1.0, (0, 0)))
for g, n, _, _ in CURVES:
    assert abs(rotation_index(g, 0, 2 * math.pi) - n) < 1e-9
ks = [plane_kappa(dented, t) for t in np.linspace(0, 2 * math.pi, 600)]
assert min(ks) < 0 < max(ks)
ARROWS = (0.6, 2.3, 4.0, 5.4)
ALT = ("Four closed curves in a row, each with small arrows along it and an index below: a figure eight with "
       "index 0, a rounded triangle with three dents with index 1, a limacon with an inner loop with index 2, and "
       "a triangle with curved inward sides and rounded sharp corners that runs clockwise with index minus 1.")


@figure("g3-gpc-rotation", size=(FULL, 1.9), panels=4, share=False, alt=ALT)
def rotation(*panels):
    for ax, (g, n, sc, d) in zip(panels, CURVES):
        ax.view(-1.6, 1.6, -1.9, 1.45)
        d = np.asarray(d, float)
        ax.path([sc * g(t) + d for t in np.linspace(0, 2 * math.pi, 400)], color="ink", width=1.1, closed=True)
        for t in ARROWS:
            p, q = sc * g(t) + d, sc * g(t + 0.08) + d
            ax.arrow(p, p + 0.3 * (q - p) / np.linalg.norm(q - p), color="accent", width=1.0)
        ax.label((0, -1.55), rf"\text{{index }} {{{n}}}", pos="below", size="footnotesize")
