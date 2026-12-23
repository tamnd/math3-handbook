"""G8, Chapter 9, fig:rtop-opening.

(a) The hinge with the sides 1, 1 and the angle 60 degrees in polar coordinates (r, theta) around its corner, and the third side in the model
planes of curvature 1, 0 and -1. The geodesic at the distance h from the corner, with its nearest point in the direction 0, satisfies
tan r = tan h / cos theta for k = 1, r = h / cos theta for k = 0, and tanh r = tanh h / cos theta for k = -1. (b) The distance of the ends as a
function of the angle, from the law of cosines. The program checks the distances 0.86851, 1 and 1.11633.
"""

import math

import numpy as np

from g8rcurkit import Plot
from g8rtopkit import side
from mhb.figlib import FULL, figure

T = math.pi / 6
F = {1: (math.tan, math.atan), 0: (lambda r: r, lambda r: r), -1: (math.tanh, math.atanh)}
COLORS = {1: "series1", 0: "ink", -1: "series2"}
VALUES = {1: 0.86851, 0: 1.0, -1: 1.11633}
for k, v in VALUES.items():
    assert abs(side(k, 1, 1, math.pi / 3) - v) < 1e-5


def third(k, n=60):
    f, inv = F[k]
    return [(inv(f(1) * math.cos(T) / math.cos(t)), t + T) for t in np.linspace(-T, T, n + 1)]


ALT = ("On the left two lines of the same length from one point, and three curves that join their ends: a straight one, one that bends "
       "away from the point and one that bends towards it. On the right three rising curves from 0 with one marked point on each at the "
       "same angle.")


@figure("g8-rtop-opening", size=(FULL, 2.3), panels=2, ratios=(1.0, 1.25), share=False, alt=ALT)
def picture(a, b):
    ends = [(1, 0), (math.cos(2 * T), math.sin(2 * T))]
    for e in ends:
        a.path([(0, 0), e], color="ink", width=1.2)
    for k in (1, 0, -1):
        a.path([(r * math.cos(t), r * math.sin(t)) for r, t in third(k)], color=COLORS[k], width=1.3)
    a.path([(0.17 * math.cos(t), 0.17 * math.sin(t)) for t in np.linspace(0, 2 * T, 21)], color="muted", width=0.6)
    a.label((0.17 * math.cos(T), 0.17 * math.sin(T)), r"60^\circ", pos="above right", size="footnotesize", gap=1)
    a.point((0, 0), "q", pos="left", r=1.7)
    for e in ends:
        a.point(e, r=1.7)
    a.label((0.5, 0), "1", pos="below", size="footnotesize", gap=3)
    a.label((0.25, math.sin(2 * T) / 2), "1", pos="left", size="footnotesize", gap=4)
    p = Plot(b, (0, math.pi), (0, 2.1), xlabel=r"\alpha", W=3.0, H=2.2, xticks=[(math.pi / 3, r"60^\circ"), (math.pi, r"180^\circ")],
             yticks=[(1, "1"), (2, "2")])
    p.path([(math.pi / 3, 0), (math.pi / 3, 1.11633)], color="muted", width=0.4, dash="dashed")
    for k in (1, 0, -1):
        p.f(lambda g: side(k, 1, 1, g), 0, math.pi, color=COLORS[k], width=1.3)
        p.dot((math.pi / 3, VALUES[k]), r=1.7, color=COLORS[k])
    p.label((1.55, side(-1, 1, 1, 1.55)), "k=-1", pos="above left", color="series2", gap=2)
    p.label((2.05, side(1, 1, 1, 2.05)), "k=1", pos="below right", color="series1", gap=2)
