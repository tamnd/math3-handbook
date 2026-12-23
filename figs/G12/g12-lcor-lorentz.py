"""G12, Chapter 4, fig:lcor-lorentz.

(a) The light cone for x_2 = 0. (b) The boost of rapidity 1 in the plane of x_3 and x_0.

The program computes A X A* for A = diag(e^(1/2), e^(-1/2)) and checks that the light lines are stretched by e and 1/e, that
(0, 1) goes to (sinh 1, cosh 1), and that the determinant stays the same.
"""

import math

import numpy as np

from g12glieakit import Scene
from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

A = np.diag([math.exp(0.5), math.exp(-0.5)])


def boost(x3, x0):
    x = np.diag([x0 + x3, x0 - x3])
    y = A @ x @ A.T
    assert math.isclose(np.linalg.det(y), np.linalg.det(x), abs_tol=1e-9)
    return (y[0, 0] - y[1, 1]) / 2, (y[0, 0] + y[1, 1]) / 2


END = boost(0, 1)
assert np.allclose(END, (math.sinh(1), math.cosh(1))) and np.allclose(END, (1.1752, 1.5431), atol=5e-5)
assert np.allclose(boost(1, 1), (math.e, math.e)) and np.allclose(boost(-1, 1), (-1 / math.e, 1 / math.e))
ALT = ("On the left a double cone with a vertical axis x0 and two horizontal axes x1 and x3. On the right a plane with two "
       "crossing light lines and one branch of a hyperbola above them. An arrow along the hyperbola leads from (0, 1) to "
       "(1.18, 1.54). Arrows on the light lines point away from 0 on the right and to 0 on the left.")


@figure("g12-lcor-lorentz", size=(FULL, 2.5), panels=2, share=False, view=(-62, 16), alt=ALT)
def lorentz(l, r):
    s = Scene(l)
    for sg in (1, -1):
        s.surface(lambda h, t: (h * math.cos(t), h * math.sin(t), sg * h), np.linspace(0, 1, 9),
                  np.linspace(0, 2 * math.pi, 37), "accent", k=(0.5, 0.9))
    s.draw()
    for h in (1, -1):
        l.path([(math.cos(t), math.sin(t), h) for t in np.linspace(0, 2 * math.pi, 90)], closed=True, color="ink", width=0.7)
    l.path([(0, 0, 1), (0, 0, 1.55)], color="ink", width=0.7, arrow="->")
    l.path([(0, 0, 0), (0, 0, 1)], color="ink", width=0.5, dash="dashed")
    for p, n, pos in (((1.7, 0, 0), "x_1", "below"), ((0, 1.7, 0), "x_3", "below")):
        l.path([(0, 0, 0), p], color="ink", width=0.7, arrow="->")
        l.label(p, n, pos=pos, gap=4)
    l.label((0, 0, 1.55), "x_0", pos="right", gap=4)
    r.path([(-1.75, 0), (1.95, 0)], color="ink", width=0.6, arrow="->")
    r.path([(0, -0.35), (0, 2.1)], color="ink", width=0.6, arrow="->")
    r.label((1.95, 0), "x_3", pos="below", gap=4)
    r.label((0, 2.1), "x_0", pos="right", gap=4)
    for sg in (1, -1):
        r.path([(-0.3 * sg, -0.3), (1.8 * sg, 1.8)], color="muted", width=0.6, dash="dashed")
    r.path([(math.sinh(t), math.cosh(t)) for t in np.linspace(-1.3, 1.3, 80)], color="ink", width=0.9)
    r.path([(math.sinh(t), math.cosh(t)) for t in np.linspace(0, 0.97, 50)], color="accent", width=1.8, arrow="->")
    r.point((0, 1), "(0, 1)", pos="below left", gap=3, size="footnotesize")
    r.point(END, "(1.18, 1.54)", pos="above left", gap=4, size="footnotesize")
    p, q = 0.45, 0.45 * math.e
    r.path([(p, p), (q, q)], color="accent", width=1.4, arrow="->")
    r.path([(-1.5, 1.5), (-1.5 / math.e, 1.5 / math.e)], color="accent", width=1.4, arrow="->")
    r.label((0.8, 0.8), r"\cdot\, e", pos="below right", gap=4)
    r.label((-1.1, 1.1), r"\cdot\, e^{-1}", pos="below left", gap=4)
