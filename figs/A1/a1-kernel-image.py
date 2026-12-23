"""A1, Chapter 6, fig:kernel-image. The kernel and the image of the map of A = [[1, 0, 1], [0, 1, 1], [1, 1, 2]].

(a) In the domain, the kernel is the line through (1, 1, -1). (b) In the target, the image is the plane z = x + y,
spanned by the columns A e1, A e2, A e3 of A. The method: the program computes the rank of A by exact elimination,
checks that (1, 1, -1) spans the kernel and that each column lies in the plane z = x + y, and draws the patch of the
plane from two of the columns. Since (1, 1, -1) is also the normal of the plane, both panels share one view at a slant
to it, so that neither the line nor the plane is seen end on.
"""

import numpy as np

from mhb.figlib import FULL, Camera, figure, style
from mhb.figlib.geom import rank

A = np.array([[1, 0, 1], [0, 1, 1], [1, 1, 2]])
K = np.array([1, 1, -1])
assert rank(A.tolist()) == 2 and not (A @ K).any()           # rank 2, so the kernel is the line through K
COLS = [A[:, j] for j in range(3)]
assert all(c[2] == c[0] + c[1] for c in COLS)                 # each column lies in z = x + y
VIEW = (-80, 15)
EYE = Camera(*VIEW).eye
assert 0.5 < abs(EYE @ K) / np.linalg.norm(K) < 0.7         # K is the normal of the plane: show both at a slant


ALT = ("(a) Axes x, y, z and a line labelled ker A through the origin, with an arrow on it to (1, 1, minus 1). (b) "
       "A shaded slanted plane labelled im A through the origin, holding the arrows A e1, A e2 and A e3.")


@figure("a1-kernel-image", size=(FULL, 2.4), panels=2, view=VIEW, alt=ALT)
def kernel_image(a, b):
    a.axes3(length=(1.8, 1.8, 2.3), labels=("x", "y", "z"))
    # in (b) the y-axis is behind the patch and its end is crowded by A e1 and A e2; (a) names it in the same view
    b.axes3(length=(1.8, 1.8, 2.3), labels=("x", "", "z"))
    a.segment3(-1.5 * K, 1.5 * K, color="accent", width=style.CURVE)
    a.arrow3((0, 0, 0), K, color="ink", label=r"(1, 1, -1)", pos="above right")
    a.point(0.0 * K)
    a.label(-1.4 * K, r"\ker A", pos="above right", color="accent")
    u, v = COLS[0], COLS[1]
    s0, s1 = -0.7, 1.25
    patch = [s0 * u + s0 * v, s1 * u + s0 * v, s1 * u + s1 * v, s0 * u + s1 * v]
    b.polygon3(patch, k=0.8, opacity=0.7)
    # each label sits inside the patch, at a point along its arrow, clear of the edges of the patch
    for j, (col, at, where) in enumerate(zip(COLS, (0.7, 0.6, 0.75), ("below", "left", "left"), strict=True)):
        b.arrow3((0, 0, 0), col)
        b.label(at * col, rf"A\mathbf{{e}}_{j + 1}", pos=where)
    b.label(-0.15 * u - 0.3 * v, r"\operatorname{im} A", pos="center", color="accent")
    a.caption = "the kernel, in the domain"
    b.caption = "the image, in the target"
