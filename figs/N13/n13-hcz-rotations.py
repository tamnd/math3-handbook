"""N13, Chapter 4, fig:hcz-rotations. The lines of one direction.

theta is the unit vector of the angle 25 degrees. Left: the line through x in the direction theta with the segment |t| < eps cut
out. Right: the lines x' + s theta for the points x' on the line through 0 that is orthogonal to theta.
"""

import math

from mhb.figlib import FULL, figure

A = math.radians(25)
TH, PE = (math.cos(A), math.sin(A)), (-math.sin(A), math.cos(A))
assert abs(TH[0] * PE[0] + TH[1] * PE[1]) < 1e-15


def at(s, h):
    return (s * TH[0] + h * PE[0], s * TH[1] + h * PE[1])


ALT = ("Two panels. Left: a slanted line through a point x, with a short dotted gap around x and an arrow for the direction. "
       "Right: seven parallel slanted lines and a dashed line orthogonal to them through 0. A point x lies on one of the "
       "lines, and x' is the point where this line meets the dashed one.")


@figure("n13-hcz-rotations", size=(FULL * 0.95, 1.9), panels=2, share=True, alt=ALT)
def rotations(left, right):
    e = 0.42
    left.segment(at(-2, 0), at(-e, 0), color="accent", width=1.3)
    left.segment(at(e, 0), at(2, 0), color="accent", width=1.3)
    left.segment(at(-e, 0), at(e, 0), color="muted", width=0.7, dash="dotted")
    for s in (-e, e):
        left.point(at(s, 0), color="accent", hollow=True, r=1.7)
    left.point((0, 0), color="ink", r=1.8)
    left.label((0, 0), "x", pos="below right", size="small", gap=3)
    left.label(at(-e, 0), r"x - \varepsilon\theta", pos="above left", size="scriptsize", gap=3)
    left.label(at(e, 0), r"x + \varepsilon\theta", pos="above left", size="scriptsize", gap=3)
    left.arrow(at(0.9, -0.5), at(1.6, -0.5), color="ink", width=1.0)
    left.label(at(1.25, -0.5), r"\theta", pos="below right", size="small", gap=3)
    left.caption = r"one line without $|t| < \varepsilon$"
    for k in range(-3, 4):
        right.segment(at(-2, 0.35 * k), at(2, 0.35 * k), color="accent", width=1.3 if k == 2 else 0.7)
    right.segment(at(0, -1.3), at(0, 1.3), color="muted", width=0.8, dash="dashed")
    right.point(at(0, 0), color="ink", r=1.6)
    right.label(at(0, 0), "0", pos="below right", size="scriptsize", gap=3)
    right.point(at(0, 0.7), color="ink", r=1.8)
    right.label(at(0, 0.7), "x'", pos="above left", size="small", gap=3)
    right.point(at(1.3, 0.7), color="ink", r=1.8)
    right.label(at(1.3, 0.7), r"x = x' + s\theta", pos="above left", size="scriptsize", gap=3)
    right.caption = r"all lines in the direction $\theta$"
