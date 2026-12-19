"""A1, Chapter 8, fig:diagonal-powers. The powers of A/4 for A = [[4, 1], [2, 3]] in two sets of coordinates.

x_k = (A/4)^k x0 for x0 = (0, 1.5) = 0.5 v1 - 0.5 v2 and k = 0, ..., 8. (a) The points in the usual coordinates,
with the eigenlines of v1 = (1, 1) (accent) and v2 = (1, -2) (dashed). (b) The same points in the coordinates
(c1, c2) of the eigenbasis: c1 = 0.5 (5/4)^k and c2 = -0.5 (1/2)^k. The method: the program computes x_k by
repeated multiplication and asserts that its eigen coordinates are the two powers.
"""

import numpy as np
from c8kit import A, V1, V2

from mhb.figlib import FULL, figure, style

P = np.column_stack([V1, V2])
X0 = np.array([0.0, 1.5])
XS = [X0]
for _ in range(8):
    XS.append((A / 4) @ XS[-1])
CS = [np.linalg.solve(P, x) for x in XS]
assert all(np.allclose(cv, (0.5 * 1.25 ** k, -0.5 * 0.5 ** k)) for k, cv in enumerate(CS))
ALT = ("Two panels. Left: nine points that start on the vertical axis and bend toward a diagonal line. Right: the "
       "same nine points in eigen coordinates, moving right and toward the horizontal axis on a smooth curve.")


@figure("a1-diagonal-powers", size=(FULL, 2.5), panels=2, share=False, aspect="auto", alt=ALT)
def diagonal_powers(a, b):
    a.view(-0.6, 3.3, -0.6, 3.3)
    a.axes(-0.6, 3.3, -0.6, 3.3, xlabel="x", ylabel="y", xticks=[1, 2, 3], yticks=[1, 2, 3], zero="")
    a.line((0, 0), V1, color="accent", width=style.CTRL)
    a.line((0, 0), V2, color="muted", width=style.CTRL, dash="dashed")
    a.polyline([tuple(x) for x in XS], color="muted", width=style.CTRL)
    for k, x in enumerate(XS):
        a.point(x, color="ink", r=1.5)
        if k in (0, 1, 8):
            a.label(x, rf"\mathbf{{x}}_{k}", pos="left" if k < 8 else "below right", size="footnotesize")
    b.axes(-0.3, 3.3, -0.6, 0.2, xlabel="c_1", ylabel="c_2", xticks=[1, 2], yticks=[-0.5], zero="",
           xticklabels=["", ""])
    for t in (1, 2):   # the points come up to the axis from below, so the numbers go above it
        b.label((t, 0), str(t), pos="above", size="footnotesize", gap=2.6)
    b.polyline([tuple(cv) for cv in CS], color="muted", width=style.CTRL)
    for k, cv in enumerate(CS):
        b.point(cv, color="accent", r=1.5)
        if k in (0, 1, 2, 8):
            b.label(cv, rf"\mathbf{{x}}_{k}", pos="above" if k == 8 else ("left" if k else "right"), size="footnotesize")
    a.caption = r"coordinates $x, y$"
    b.caption = r"coordinates $c_1, c_2$"
