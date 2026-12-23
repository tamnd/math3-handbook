"""G12, Chapter 4, fig:lcor-leaf.

(a) A flat chart. The horizontal lines are pieces of S, and a curve in S stays in one of them. (b) The figure eight
(sin 2u, sin u) for -pi < u < pi, with a path that is smooth in the plane and jumps in the line.

The program checks that both ends of the line and its middle go to the crossing, and that the path through the crossing has
one tangent direction there, which is not the tangent of the middle branch.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

E8 = lambda u: np.array([math.sin(2 * u), math.sin(u)])
D8 = lambda u: np.array([2 * math.cos(2 * u), math.cos(u)])
assert np.allclose(E8(0), 0) and np.allclose(E8(math.pi), 0) and np.allclose(E8(-math.pi), 0)
assert np.allclose(D8(math.pi), D8(-math.pi)) and abs(np.linalg.det([D8(math.pi), D8(0)])) > 1
END = 0.75
HEIGHTS = [0.17, 0.36, 0.44, 0.68, 0.98, 1.23, 1.31, 1.62, 1.79]
ALT = ("On the left a square with nine horizontal lines at different heights. A thick arrow runs along one line. On the "
       "right a figure eight. A dashed arrow passes the crossing on one branch. Below is a line from -pi to pi. On it the "
       "dashed path leaves on the right side and comes back on the left side, and the point 0 is marked.")


@figure("g12-lcor-leaf", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def leaf(l, r):
    l.polygon([(0, 0), (2.4, 0), (2.4, 2), (0, 2)], fill=tint("ink", 0.96), color="muted", width=0.5)
    for h in HEIGHTS:
        l.path([(0, h), (2.4, h)], color="ink", width=0.6)
    l.path([(0.5, 0.98), (1.7, 0.98)], color="accent", width=2.0, arrow="->")
    l.point((0.5, 0.98), color="accent", r=2.0)
    l.label((2.4, 1.31), r"S \cap U", pos="right", gap=4)
    l.label((0, 1.9), "U", pos="left", gap=4)
    r.path([E8(u) for u in np.linspace(-math.pi + END, math.pi - END, 161)], color="ink", width=1.1)
    r.path([E8(u) for u in np.linspace(math.pi - END, math.pi, 30)]
           + [E8(u) for u in np.linspace(-math.pi, -math.pi + END, 30)][1:],
           color="accent", width=1.6, dash="dashed", arrow="->")
    r.point((0, 0), r=2.0)
    s, y = 1.15 / math.pi, -1.55
    r.path([(-s * (math.pi - END), y), (s * (math.pi - END), y)], color="ink", width=1.1)
    r.path([(s * (math.pi - END), y), (s * math.pi - 0.05, y)], color="accent", width=1.6, dash="dashed", arrow="->")
    r.path([(-s * math.pi + 0.05, y), (-s * (math.pi - END), y)], color="accent", width=1.6, dash="dashed", arrow="->")
    r.point((0, y), "0", pos="below", gap=4, r=2.0)
    r.point((-s * math.pi, y), r"-\pi", pos="below", gap=4, hollow=True)
    r.point((s * math.pi, y), r"\pi", pos="below", gap=4, hollow=True)
