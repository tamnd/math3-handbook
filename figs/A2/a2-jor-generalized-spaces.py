"""A2, Chapter 6, fig:jor-generalized-spaces. The generalized eigenspaces of B in ex:jor-three.

B = [[3, 1, 0], [0, 3, 0], [1, 1, 2]]. G_3 = ker (B - 3I)^2 is the plane z = x, spanned by the eigenvector
(1, 0, 1) and by e_2 with (B - 3I) e_2 = (1, 0, 1). G_2 is the line of e_3. The vector (1, 0, 0) is (1, 0, 1) in
the plane plus (0, 0, -1) on the line. The method: the program checks these facts with integer matrices, then draws
a patch of the plane, the line and the vectors.
"""

import numpy as np

from mhb.figlib import WIDE, figure

B = np.array([[3, 1, 0], [0, 3, 0], [1, 1, 2]])
I3 = np.eye(3, dtype=int)
S3, S2 = B - 3 * I3, B - 2 * I3
V1, E2, E3 = np.array([1, 0, 1]), np.array([0, 1, 0]), np.array([0, 0, 1])
assert not (S3 @ V1).any() and (S3 @ E2 == V1).all()
assert not (S3 @ S3 @ np.array([1, 0, 1])).any() and not (S3 @ S3 @ E2).any()
assert not (S2 @ E3).any()
assert ((V1 + np.array([0, 0, -1])) == np.array([1, 0, 0])).all()

ALT = ("A drawing in space with three axes. A shaded plane through the origin holds the points with z equal to x. "
       "In it are the vector (1, 0, 1), an eigenvector, and the vector e2, which B minus 3I sends to (1, 0, 1). A "
       "second line, the z axis, is the generalized eigenspace for 2. The vector (1, 0, 0) is drawn as the sum of "
       "(1, 0, 1) in the plane and (0, 0, -1) on the line.")


@figure("a2-jor-generalized-spaces", size=(WIDE, 2.9), view=(-25, 22), alt=ALT)
def generalized_spaces(c):
    s = 1.35
    corners = [(-s, -s, -s), (s, -s, s), (s, s, s), (-s, s, -s)]
    c.polygon3(corners, fill="accent", k=0.85, opacity=0.6)
    c.axes3(length=1.6, labels=("x", "y", ""))
    c.segment3((0, 0, -1.7), (0, 0, 1.7), color="ink", width=1.0)
    c.label((0, 0, 1.7), "G_2", pos="right")
    c.label((-s, -s, -s), "G_3", pos="below right", gap=4)
    c.arrow3((0, 0, 0), (1, 0, 1), color="accent", label=r"(1,0,1)", pos="right")
    c.arrow3((0, 0, 0), (0, 1, 0), color="accent", label="e_2", pos="below")
    c.arrow3((0, 0, 0), (1, 0, 0), color="ink", label=None)
    c.label((1, 0, 0), r"(1,0,0)", pos="above right", gap=0.8)
    c.segment3((1, 0, 1), (1, 0, 0), color="muted", dash="dashed")
    c.arrow3((0, 0, 0), (0, 0, -1), color="ink", label=r"(0,0,-1)", pos="left")
