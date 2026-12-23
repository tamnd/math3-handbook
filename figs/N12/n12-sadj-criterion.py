"""N12, Chapter 2, fig:sadj-criterion. The ranges of A + i and A - i and their orthogonal complements.

A schematic in the plane: for a closed symmetric A the ranges of A + i and A - i are closed subspaces, drawn as
lines, and their complements are ker(A* - i) and ker(A* + i) (prop:sadj-kernel-range), drawn as the orthogonal
lines. The program checks that the drawn complements are orthogonal to the ranges.
"""

import math

from mhb.figlib import figure

ANG = (20.0, -25.0)
DIRS = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in ANG]
PERP = [(-d[1], d[0]) for d in DIRS]
for d, p in zip(DIRS, PERP):
    assert abs(d[0] * p[0] + d[1] * p[1]) < 1e-12

ALT = ("Two panels, each a plane standing for the Hilbert space. Left: a line through the origin labelled "
       "ran(A + i), and the line orthogonal to it labelled ker(A* - i), with a right angle mark. Right: the same for "
       "ran(A - i) and ker(A* + i). The operator is self-adjoint when both orthogonal lines are reduced to 0.")


@figure("n12-sadj-criterion", size=(4.6, 1.9), panels=2, alt=ALT)
def criterion(left, right):
    names = ((r"\operatorname{ran}(A + i)", r"\ker(A^* - i)"), (r"\operatorname{ran}(A - i)", r"\ker(A^* + i)"))
    for c, d, p, (rn, kn) in zip((left, right), DIRS, PERP, names):
        c.rounded_rect(-1.7, -1.25, 1.7, 1.25, 0.15, color="light", width=0.5)
        c.curve([(-1.5 * d[0], -1.5 * d[1]), (1.5 * d[0], 1.5 * d[1])], color="accent")
        c.segment((-1.0 * p[0], -1.0 * p[1]), (1.0 * p[0], 1.0 * p[1]), color="ink", dash="dashed")
        c.right_angle((0, 0), d, p)
        c.point((0, 0), r=1.3)
        c.label((1.5 * d[0], 1.5 * d[1]), rn, pos="above left" if d[1] > 0 else "below left", size="scriptsize",
                color="accent", gap=3)
        c.label((1.0 * p[0], 1.0 * p[1]), kn, pos="right", size="scriptsize", gap=3)
        c.label((-1.6, 1.15), r"\mathcal{H}", pos="below right", size="scriptsize", gap=1)
