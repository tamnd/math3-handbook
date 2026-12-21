"""G5, Chapter 11, fig:pdual-intersection-torus. The curves a and b on the torus and the matrix of Q_T.

The torus is the square [0, 2] x [0, 2] with the bottom side glued to the top side (one arrow each) and the left side
glued to the right side (two arrows each). The curve a is the horizontal line y = 0.8 and the curve b the vertical
line x = 1.2; they cross once, at (1.2, 0.8). The matrix of Q_T in the basis alpha, beta is [[0, 1], [-1, 0]], as
in Section 11.6. The program checks that the matrix is alternating with determinant 1 and that the two lines meet in
one point of the open square.
"""

import numpy as np

from mhb.figlib import FULL, figure

S = 2.0
YA, XB = 0.8, 1.2
Q = np.array([[0, 1], [-1, 0]])
assert (Q.T == -Q).all() and round(np.linalg.det(Q)) == 1
assert 0 < YA < S and 0 < XB < S

ALT = ("A square whose bottom and top sides carry one arrow to the right and whose left and right sides carry two "
       "arrows up, so that it is a torus. A horizontal line a and a vertical line b cross the square and meet at "
       "one point. On the right, Q T is the two by two matrix with rows 0, 1 and minus 1, 0.")


@figure("g5-pdual-intersection-torus", size=(FULL * 0.7, 1.75), alt=ALT)
def plot(c):
    c.region([(0, 0), (S, 0), (S, S), (0, S)], color="series1", k=0.94)
    for y in (0, S):
        c.segment((0, y), (S, y), color="ink", width=0.9)
        c.arrow((0.45, y), (0.65, y), color="ink", width=0.9)
    for x in (0, S):
        c.segment((x, 0), (x, S), color="ink", width=0.9)
        c.arrow((x, 0.8), (x, 0.98), color="ink", width=0.9)
        c.arrow((x, 0.98), (x, 1.16), color="ink", width=0.9)
    c.segment((0, YA), (S, YA), color="series1", width=1.5)
    c.segment((XB, 0), (XB, S), color="series2", width=1.5)
    c.point((XB, YA), r=2.0)
    c.label((0.35, YA), "a", pos="above", color="series1", size="footnotesize")
    c.label((XB, 1.75), "b", pos="right", color="series2", size="footnotesize")
    c.label((3.6, 1.0), r"Q_T = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}", pos="center",
            size="footnotesize", box=(2.4, 1.0))
    c.view(-0.25, 4.9, -0.2, 2.2)
