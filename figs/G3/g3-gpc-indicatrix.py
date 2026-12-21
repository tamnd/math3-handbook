"""G3, Chapter 2, fig:gpc-indicatrix.

Left: the closed space curve gamma(t) = (cos t, sin t, 0.6 sin 2t), 0 <= t <= 2 pi. Right: its tangent indicatrix
T(t) = gamma'(t)/|gamma'(t)| on the unit sphere, which is drawn by its outline and its equator; the parts of the
curves behind the sphere are dotted.

The method: the program computes the length of the indicatrix, which is the total curvature of gamma, by a sum over
40000 chords and checks the value 8.95 > 2 pi (thm:gpc-fenchel). It checks that the integral of T |gamma'| dt is 0,
which is gamma(2 pi) - gamma(0); since |gamma'| > 0, no open hemisphere can contain the indicatrix.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

C = 0.6


def gamma(t):
    return np.array([math.cos(t), math.sin(t), C * math.sin(2 * t)])


def dgamma(t):
    return np.array([-math.sin(t), math.cos(t), 2 * C * math.cos(2 * t)])


def tang(t):
    v = dgamma(t)
    return v / np.linalg.norm(v)


TS = np.linspace(0, 2 * math.pi, 40001)
IND = np.array([tang(t) for t in TS])
LENGTH = float(np.linalg.norm(np.diff(IND, axis=0), axis=1).sum())
assert round(LENGTH, 2) == 8.95 and LENGTH > 2 * math.pi
SPEED = np.array([np.linalg.norm(dgamma(t)) for t in TS[:-1]])
assert np.abs((IND[:-1] * SPEED[:, None]).sum(axis=0) * (TS[1] - TS[0])).max() < 1e-9
VIEW = (-35, 25)
ALT = ("Two panels. Left: a closed space curve that runs once around a vertical axis and goes up and down twice, "
       "like the rim of a saddle. Right: a ball drawn by its outline and its equator, with a closed curve on its "
       "surface that winds around it and reaches high above and far below the equator, so that it fits in no "
       "half of the ball.")


def draw_split(ax, pts, cam, color, width):
    """Draw a curve on the sphere: solid in front, dotted behind."""
    vis = [p @ cam.eye >= 0 for p in pts]
    i = 0
    while i < len(pts):
        j = i
        while j < len(pts) and vis[j] == vis[i]:
            j += 1
        ax.path(pts[max(i - 1, 0):j], color=color, width=width if vis[i] else 0.6,
                dash="solid" if vis[i] else "dotted")
        i = j


@figure("g3-gpc-indicatrix", size=(FULL, 2.4), panels=2, view=VIEW, share=False, alt=ALT)
def indicatrix(a, b):
    a.path([gamma(t) for t in np.linspace(0, 2 * math.pi, 300)], color="ink", width=1.2, closed=True)
    a.segment3((0, 0, -0.9), (0, 0, 0.9), color="muted", width=0.5, dash="dashed")
    a.label(gamma(0.8), r"\boldsymbol{\gamma}", pos="above right")
    cam = b.camera
    b.circle((0, 0), 1.0, color="muted", width=0.6)
    eq = [np.array([math.cos(u), math.sin(u), 0.0]) for u in np.linspace(0, 2 * math.pi, 241)]
    draw_split(b, eq, cam, "muted", 0.5)
    draw_split(b, list(IND[::100]) + [IND[0]], cam, "accent", 1.2)
    b.label(tang(0.8), r"\mathbf{T}", pos="above right", color="accent", halo=True)
