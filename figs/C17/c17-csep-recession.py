"""C17, Chapter 1, fig:csep-recession. Two closed convex sets and the directions that stay in them.

Left: the region C_1 = {(x, y) : y >= x^2} above a parabola. From each point c of C_1 the ray c + t d stays in C_1 for
all t >= 0 exactly when d = (0, s) with s >= 0, so the recession cone is the upward half-line. Right: the region
C_2 = {(x, y) : x > 0, y > 0, x y >= 1} above a branch of a hyperbola. Its recession cone is the closed first
quadrant. The program checks rays from the marked points for the directions drawn, and that a slanted direction
leaves C_1.
"""

import numpy as np

from mhb.figlib import FULL, figure


def in1(p):
    return p[1] >= p[0] ** 2 - 1e-12


def in2(p):
    return p[0] > 0 and p[1] > 0 and p[0] * p[1] >= 1 - 1e-12


C1, C2 = np.array([0.4, 0.8]), np.array([1.3, 1.2])
assert in1(C1) and in2(C2)
T = np.linspace(0, 1e4, 2001)
assert all(in1(C1 + t * np.array([0, 1])) for t in T)
assert not in1(C1 + 500 * np.array([0.1, 1]))          # a slanted direction leaves the parabola region
for d in ([1, 0], [0, 1], [1, 1], [1, 3]):
    assert all(in2(C2 + t * np.array(d, float)) for t in T)
assert not in2(C2 + 10 * np.array([1.0, -0.2]))
PARA = [(x, x * x) for x in np.linspace(-1.45, 1.45, 121)]
HYP = [(x, 1 / x) for x in np.linspace(0.38, 3.2, 141)]
ALT = ("Two panels. Left: the shaded region above a parabola, a marked point c in it, and a cone of arrows from c "
       "that is only one arrow pointing straight up. Right: the shaded region above one branch of a hyperbola in the "
       "first quadrant, a marked point c in it, and the quarter plane of directions from c between the arrow to the "
       "right and the arrow up, shaded darker.")


@figure("c17-csep-recession", size=(FULL, 2.2), panels=2, share=True, alt=ALT)
def recession(left, right):
    left.view(-1.5, 1.5, -0.2, 2.2)
    left.region(PARA + [(1.45, 2.2), (-1.45, 2.2)], color="accent")
    left.curve(PARA, color="accent")
    left.point(tuple(C1), r=1.7)
    left.label(tuple(C1), "c", pos="right", gap=3)
    left.arrow(tuple(C1), (C1[0], 2.05), color="ink", width=0.9)
    left.label((-0.95, 1.6), "C_1", pos="center")
    left.caption = r"$(C_1)_\infty$ is a half-line"
    right.view(0, 3.3, 0, 2.6)
    right.region(HYP + [(3.2, 2.6), (0.38, 2.6)], color="accent")
    right.curve(HYP, color="accent")
    right.region([tuple(C2), (3.2, C2[1]), (3.2, 2.6), (C2[0], 2.6)], color="accent", k=0.55)
    right.arrow(tuple(C2), (3.0, C2[1]), color="ink", width=0.9)
    right.arrow(tuple(C2), (C2[0], 2.45), color="ink", width=0.9)
    right.point(tuple(C2), r=1.7)
    right.label(tuple(C2), "c", pos="below left", gap=3)
    right.label((0.75, 2.2), "C_2", pos="center")
    right.caption = r"$(C_2)_\infty$ is a quadrant"
