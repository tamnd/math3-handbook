"""A2, Chapter 10, fig:form-quadrics. The three quadrics x^2 + y^2 - z^2 = k for k = 1, 0, -1.

Each surface is a surface of revolution about the z-axis. It is drawn by horizontal circles (coloured) of radius
sqrt(z^2 + k) and by its curve in the plane y = 0 (black): the hyperbola x^2 - z^2 = 1, the lines x = z and x = -z,
and the hyperbola z^2 - x^2 = 1. The method: the program checks that each drawn point satisfies its equation.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

H = 1.6
s = np.linspace(0, 2 * np.pi, 73)


def Q(p):
    return p[0] ** 2 + p[1] ** 2 - p[2] ** 2


def circle(z, k):
    r = np.sqrt(z * z + k)
    return [(r * np.cos(a), r * np.sin(a), z) for a in s]


def profile(k, sign):
    """The curve of the surface in the plane y = 0 with x of the given sign, from z = -H to z = H."""
    if k >= 0:
        z = np.linspace(-H, H, 61)
        return [[(sign * np.sqrt(v * v + k), 0.0, v) for v in z]]
    x = np.linspace(-np.sqrt(H * H + k), np.sqrt(H * H + k), 61)
    return [[(u, 0.0, sign * np.sqrt(u * u - k)) for u in x]]


LEVELS = {1: [-1.5, -0.75, 0, 0.75, 1.5], 0: [-1.5, -1.0, -0.5, 0.5, 1.0, 1.5], -1: [-1.5, -1.25, -1.05, 1.05, 1.25, 1.5]}
for k, zs in LEVELS.items():
    for z in zs:
        assert np.allclose([Q(p) for p in circle(z, k)], k)
    for sign in (1, -1):
        for curve in profile(k, sign):
            assert np.allclose([Q(p) for p in curve], k)

ALT = ("Three surfaces about a vertical axis, each drawn by coloured horizontal circles and black curves in one "
       "vertical plane. Left: a hyperboloid of one sheet, a tube with a narrow waist. Middle: a double cone. "
       "Right: a hyperboloid of two sheets, one bowl opening up and one opening down, with a gap between them.")


def draw(cv, k):
    for z in LEVELS[k]:
        pts = circle(z, k)
        for p, q in zip(pts, pts[1:]):
            cv.segment3(p, q, color="accent", width=style.VECTOR)
    for sign in (1, -1):
        for curve in profile(k, sign):
            for p, q in zip(curve, curve[1:]):
                cv.segment3(p, q, color="ink", width=style.VECTOR)
    cv.segment3((0, 0, -H - 0.2), (0, 0, H + 0.3), color="muted", width=style.CONSTR, dash="dashed")


@figure("a2-form-quadrics", size=(FULL, 2.2), panels=3, view=(-60, 18), alt=ALT)
def quadrics(a, b, c):
    for cv, k in ((a, 1), (b, 0), (c, -1)):
        draw(cv, k)
        cv.caption = f"$k = {k}$"
