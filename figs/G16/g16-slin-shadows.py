"""G16, Chapter 1, fig:slin-shadows. The shadows of the unit ball of R^4 on the plane of q_1 and p_1 under three maps.

A map with the rows u and v for q_1 and p_1 sends the ball to a set whose shadow is the image of the unit disc in the
plane of u and v. The program finds the outline from the singular value decomposition of the two rows, and it asserts
which of the maps keep the form and the areas pi, pi/9 and pi sqrt 2 to 1e-12.
"""

import math

import numpy as np

from mhb.figlib import figure

# The order of the coordinates is q_1, p_1, q_2, p_2.
OMEGA = np.array([[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]], float)
MAPS = (np.diag([1 / 3, 3, 1 / 3, 3]), np.diag([1 / 3, 1 / 3, 3, 3]),
        np.array([[1, 0, 0, 1], [0, 1, 0, 0], [0, 1, 1, 0], [0, 0, 0, 1]], float))
AREAS = (math.pi, math.pi / 9, math.pi * math.sqrt(2))
KEEPS = (True, False, True)
T = np.linspace(0, 2 * math.pi, 181)


def outline(P):
    """The outline of the shadow, and its area."""
    u, s, _ = np.linalg.svd(P[:2])
    return (u @ np.array([s[0] * np.cos(T), s[1] * np.sin(T)])).T, math.pi * s[0] * s[1]


for P, area, keeps in zip(MAPS, AREAS, KEEPS):
    assert (np.max(abs(P.T @ OMEGA @ P - OMEGA)) < 1e-12) == keeps
    assert abs(outline(P)[1] - area) < 1e-12 and abs(np.linalg.det(P) - 1) < 1e-12

ALT = ("Three panels with axes q1 and p1 and a dashed unit circle. The shaded shadows are a tall thin ellipse from -3 "
       "to 3, a small disc inside the circle, and an ellipse a little wider than the circle and of the same height.")


@figure("g16-slin-shadows", size=(5.0, 2.75), panels=3, alt=ALT)
def shadows(*cs):
    for c, P, words in zip(cs, MAPS, (r"area $\pi$", r"area $\pi/9$", r"area $\pi\sqrt2$")):
        c.view(-1.75, 2.15, -3.25, 3.85)
        pts, _ = outline(P)
        c.region(pts, color="accent", k=0.8, edge="accent", width=1.2)
        c.axes(-1.65, 1.65, -3.2, 3.2, xlabel="q_1", ylabel="p_1", xticks=(), yticks=(), over=0.2, zero="")
        c.circle((0, 0), 1, color="ink", dash="dashed", width=0.8)
        c.caption = words
