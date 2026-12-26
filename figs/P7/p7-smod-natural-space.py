"""P7, Chapter 1, fig:smod-natural-space. The natural parameter spaces of the gamma family and of the normal family.

The gamma law with shape a and rate b has eta = (a, -b). The law N(theta, theta^2) has eta = (1/theta, -1/(2 theta^2)).
The program checks that these points lie on the curve eta_2 = -eta_1^2 / 2.
"""

import numpy as np

from mhb.figlib import FULL, figure

GAMMA = [(1.0, -1.0), (3.0, -2.0)]


def eta(m, var):
    return m / var, -1 / (2 * var)


E1 = np.linspace(0.0, 2.6, 80)[1:]
CURVE = [(float(e), float(-e * e / 2)) for e in E1]
for e, f in CURVE:
    th = 1 / e
    g = eta(th, th * th)
    assert abs(g[0] - e) < 1e-9 and abs(g[1] - f) < 1e-9
ONE, HALF = eta(1.0, 1.0), eta(0.5, 0.25)
assert np.allclose(ONE, (1, -0.5)) and np.allclose(HALF, (2, -2))

ALT = ("(a) The quadrant with a positive first and a negative second coordinate is shaded, and its two edges are dashed. Two "
       "points are marked, at (1, -1) and at (3, -2). (b) The half-plane below the horizontal axis is shaded, and the axis is dashed. A "
       "curve starts at the origin and falls to the right as a half of a parabola, with marked points at (1, -1/2) and "
       "(2, -2).")


@figure("p7-smod-natural-space", size=(0.9 * FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def spaces(a, b):
    a.view(-0.9, 4.4, -3.5, 0.75)
    a.region([(0, 0), (4, 0), (4, -3.4), (0, -3.4)], color="accent")
    a.arrow((-0.6, 0), (4.35, 0), color="ink", width=0.5)
    a.arrow((0, -3.4), (0, 0.7), color="ink", width=0.5)
    a.label((4.3, 0), "\\eta_1", pos="above", size="footnotesize")
    a.label((0, 0.6), "\\eta_2", pos="left", size="footnotesize")
    a.segment((0, 0), (4, 0), color="accent", width=1.2, dash="dashed")
    a.segment((0, 0), (0, -3.4), color="accent", width=1.2, dash="dashed")
    a.point(GAMMA[0], "(1,-1)", pos="right", size="footnotesize")
    a.point(GAMMA[1], "(3,-2)", pos="below", size="footnotesize")
    a.label((1.1, -2.7), "\\Xi", pos="center", color="accent")
    a.caption = "gamma laws"
    b.view(-2.6, 3.1, -3.5, 0.75)
    b.region([(-2.5, 0), (2.9, 0), (2.9, -3.4), (-2.5, -3.4)], color="accent")
    b.arrow((-2.5, 0), (3.05, 0), color="ink", width=0.5)
    b.arrow((0, -3.4), (0, 0.7), color="ink", width=0.5)
    b.label((2.95, 0), "\\eta_1", pos="above", size="footnotesize")
    b.label((0, 0.6), "\\eta_2", pos="left", size="footnotesize")
    b.segment((-2.5, 0), (2.9, 0), color="accent", width=1.2, dash="dashed")
    b.curve(CURVE, color="accent", width=1.4)
    b.point(ONE, "\\theta=1", pos="above right", size="footnotesize")
    b.point(HALF, "\\theta=\\tfrac12", pos="left", size="footnotesize")
    b.label((-1.5, -2.7), "\\Xi", pos="center", color="accent")
    b.caption = "normal laws"
