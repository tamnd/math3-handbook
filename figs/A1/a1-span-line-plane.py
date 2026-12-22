"""A1, Chapter 1, fig:span-line-plane.

The span of one vector in R^3 is a line; the span of two vectors that are not on one line is a plane.

The method: the plane is drawn as the combinations s w1 + t w2 for |s|, |t| <= 1.3; the program checks that w1, w2
and w1 + w2 satisfy x + y - z = 0, and that w1 x w2 is not zero, so the span is a plane and not a line.
"""

import numpy as np

from mhb.figlib import FILL, figure, tint

W1, W2 = np.array([1, 0, 1]), np.array([0, 1, 1])
S = W1 + W2
assert all(p[0] + p[1] - p[2] == 0 for p in (W1, W2, S))
assert np.any(np.cross(W1, W2) != 0)
O = np.zeros(3)
AXES = (2.4, 2.4, 2.6)
R = 1.3
VIEW = (32, 18)


ALT = ("(a) Axes x, y, z and a line through the origin, with an arrow w1 and dots at 2 w1 and minus w1. (b) A "
       "shaded plane with grid lines through the origin, holding the arrows w1, w2 and w1 + w2, with dashed lines "
       "completing the parallelogram.")


@figure("a1-span-line-plane", size=(5.1, 2.3), panels=2, view=VIEW, alt=ALT)
def spans(a, b):
    a.axes3(AXES)
    a.path([-1.7 * W1, 2.0 * W1], color="accent", width=1.2, layer=FILL)     # under the arrow of w1
    a.arrow3(O, W1, label=r"\mathbf{w}_1", pos="right")
    a.point(-W1, r"-\mathbf{w}_1", pos="right")
    a.point(2 * W1, r"2\mathbf{w}_1", pos="right")
    a.caption = "one vector: a line"

    b.polygon3([s * W1 + t * W2 for s, t in [(-R, -R), (R, -R), (R, R), (-R, R)]], k=0.88, edge="accent")
    b.axes3(AXES)
    for k in (-1, 0, 1):
        b.segment3(k * W1 - R * W2, k * W1 + R * W2, color=tint("accent", 0.6), width=0.4)
        b.segment3(-R * W1 + k * W2, R * W1 + k * W2, color=tint("accent", 0.6), width=0.4)
    b.segment3(W1, S, color="muted", width=0.5, dash="dashed")
    b.segment3(W2, S, color="muted", width=0.5, dash="dashed")
    # the labels sit on the grid of the plane, so each has a halo
    b.arrow3(O, W1)
    b.label(W1, r"\mathbf{w}_1", pos="left", halo=True)
    b.arrow3(O, W2)
    b.label(W2, r"\mathbf{w}_2", pos="right", halo=True)
    b.arrow3(O, S, color="accent")
    b.label(S, r"\mathbf{w}_1+\mathbf{w}_2", pos="above right", color="accent", halo=True)
    b.caption = "two vectors: a plane"
