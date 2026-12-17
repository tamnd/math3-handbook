"""A6, Chapter 3, fig:proj-idempotent. The image and the kernel of the idempotent e = (1 1; 0 0) on k^2.

e sends (x, y) to (x + y, 0). Its image is the line spanned by (1, 0) and its kernel the line spanned by (1, -1), and
k^2 is their direct sum: v = e v + (v - e v). The figure takes v = (1, 2), with e v = (3, 0) and v - e v = (-2, 2).
The program checks e^2 = e, trace e = rank e = 1, e (1, 0) = (1, 0), e (1, -1) = 0, that v - e v lies in the kernel,
and that the segment from v to e v is parallel to the kernel: e projects onto the image along the kernel.
"""

import numpy as np

from mhb.figlib import FULL, figure

E = np.array([[1, 1], [0, 0]])
assert (E @ E == E).all() and np.trace(E) == 1 and np.linalg.matrix_rank(E) == 1
U, W = np.array([1, 0]), np.array([1, -1])
assert (E @ U == U).all() and (E @ W == 0).all()
V = np.array([1, 2])
EV = E @ V
assert (EV == [3, 0]).all() and (E @ (V - EV) == 0).all()
assert np.cross(np.append(V - EV, 0), np.append(W, 0))[2] == 0

ALT = ("A plane with two lines through the origin. The horizontal line is the image of e, drawn in one colour; "
       "the line of slope minus 1 is the kernel of e, drawn in a second colour. The vector v = (1, 2) points up and "
       "to the right. A dashed segment parallel to the kernel goes from the tip of v down to e v = (3, 0) on the "
       "image line, and the vector v minus e v = (-2, 2) lies on the kernel line, so v is the sum of e v and v minus "
       "e v. In a corner, the matrix e with rows 1, 1 and 0, 0.")


@figure("a6-proj-idempotent", size=(FULL, 2.2), alt=ALT)
def idempotent(c):
    c.segment((-2.9, 0), (4.2, 0), color="series1", width=1.2)
    c.segment((-2.4, 2.4), (1.6, -1.6), color="series2", width=1.2)
    c.label((4.2, 0), r"\operatorname{im} e", pos="right", color="series1")
    c.label((1.6, -1.6), r"\ker e", pos="right", color="series2")
    c.region([(0, 0), tuple(EV), tuple(V), tuple(V - EV)], color="light", k=0.6)
    c.arrow((0, 0), tuple(V), width=0.9, label="v", pos="above left", at=0.7)
    c.arrow((0, 0), tuple(EV), color="series1", width=1.0, label="e\\,v", pos="below", at=0.85)
    c.arrow((0, 0), tuple(V - EV), color="series2", width=1.0, label="v - e\\,v", pos="above right", at=0.6)
    c.segment(tuple(V), tuple(EV), color="muted", width=0.5, dash="dashed")
    c.segment(tuple(V), tuple(V - EV), color="muted", width=0.5, dash="dashed")
    c.point((0, 0), "0", pos="below", r=1.5)
    c.label((3.2, 1.9), r"e = \begin{pmatrix} 1 & 1 \\ 0 & 0 \end{pmatrix}", pos="center", box=(1.6, 0.8))
    c.label((3.2, 1.0), r"k^2 = \operatorname{im} e \oplus \ker e", pos="center", size="footnotesize")
