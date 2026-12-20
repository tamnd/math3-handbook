"""F7, Chapter 11, fig:idty-j. Path induction as a path whose free end slides back to its start.

The path p from x to y is a cubic Bézier curve. Each of the three panels keeps the part of p from the parameter 0
to a parameter s, for s = 1, 1/2 and 0, so the free end is p(s). The program checks that the free end at s = 0 is
x, that the kept length falls as s falls, and that the kept part at s = 0 is a single point, the path refl_x.
"""

import numpy as np

from f7idty import bezier, mid_arrow
from mhb.figlib import FULL, figure

H = 1.35
W = FULL / 3                   # the width of a panel
STEPS = (1.0, 0.5, 0.0)        # the parameter of the free end in each panel
N = 61


def path(x0):
    return bezier((x0 + 0.3, 0.6), (x0 + 0.6, 1.3), (x0 + 1.15, 0.0), (x0 + 1.45, 0.75), n=N)


def kept(pts, s):
    return pts[: int(round(s * (N - 1))) + 1]


LENGTHS = [float(np.linalg.norm(np.diff(kept(path(0), s), axis=0), axis=1).sum()) for s in STEPS]
assert LENGTHS[0] > LENGTHS[1] > LENGTHS[2] == 0.0
assert np.allclose(kept(path(0), 0.0)[-1], path(0)[0]) and len(kept(path(0), 0.0)) == 1
BELOW = (r"C\,x\,y\,p", None, r"c\,x : C\,x\,x\,\mathrm{ref\mkern1mu l}_x")
ALT = ("Three panels. On the left a point x and a curved path p to a free end y, with the property C x y p written "
       "below. In the middle the free end has slid half way back along p, and the rest of p is dashed. On the right "
       "the end has reached x, the path is the constant path refl x, and the case c x of path induction is written "
       "below. Arrows lead from each panel to the next.")


@figure("f7-idty-j", size=(FULL, H), alt=ALT)
def j_figure(c):
    c.view(0, FULL, 0, H)
    for i, s in enumerate(STEPS):
        x0 = i * W + 0.1
        pts = path(x0)
        part = kept(pts, s)
        if s < 1:
            c.curve(pts[len(part) - 1:], color="muted", width=0.5, dash="dashed")
        if len(part) > 1:
            c.curve(part, color="series1", width=0.9)
            mid_arrow(c, part, color="series1", at=0.5)
            c.label(part[int(np.argmax(part[:, 1]))], "p", pos="above", color="series1", size="footnotesize")
        c.point(pts[0], "x", pos="left" if s > 0 else "below left")
        if s == 1:
            c.point(part[-1], "y", pos="right", color="series2")
        elif s > 0:
            c.point(part[-1], "y", pos="above right", color="series2")
        else:
            c.circle(pts[0], 0.07, color="series1", width=0.7)
            c.label((pts[0][0] - 0.05, pts[0][1] + 0.07), r"\mathrm{ref\mkern1mu l}_x", pos="above left",
                    color="series1", size="footnotesize")
        if BELOW[i]:
            c.label((x0 + W / 2 - 0.1, 0.05), BELOW[i], pos="center", size="footnotesize")
        if i < 2:
            c.arrow((x0 + W - 0.3, 1.2), (x0 + W, 1.2), color="muted", width=0.6)
