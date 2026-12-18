"""C4, Chapter 1, fig:cvxs-farkas. The two cases of Farkas's lemma for the matrix A with the columns a1 = (1, 0),
a2 = (1, 1) and a3 = (0, 1), whose cone is the closed quadrant x, y >= 0.

(a) b = (2, 3) lies in the cone: b = 2 a2 + a3, so Ax = b has the solution x = (0, 2, 1) >= 0. (b) b = (1, -1) lies
outside. Its projection onto the cone is p = (1, 0), and y = p - b = (0, 1) is the certificate: A^T y = (0, 1, 1) >= 0
and <b, y> = -1 < 0. The line <y, z> = 0 has the cone on one side and b on the other. The program checks these
numbers in exact arithmetic."""

from mhb.figlib import FULL, figure

A = [(1, 0), (1, 1), (0, 1)]
B1, X1 = (2, 3), (0, 2, 1)
assert tuple(sum(x * a[i] for x, a in zip(X1, A)) for i in range(2)) == B1 and min(X1) >= 0
B2 = (1, -1)
P = (max(B2[0], 0), max(B2[1], 0))                       # the projection onto the quadrant clips each coordinate
assert P == (1, 0)
Y = (P[0] - B2[0], P[1] - B2[1])
assert Y == (0, 1)
assert tuple(a[0] * Y[0] + a[1] * Y[1] for a in A) == (0, 1, 1)
assert B2[0] * Y[0] + B2[1] * Y[1] == -1
BOX = (-0.9, 3.0, -1.5, 3.4)
QUAD = [(0, 0), (BOX[1], 0), (BOX[1], BOX[3]), (0, BOX[3])]

ALT = ("Two panels, each with a tinted quarter plane, the cone of the three arrows a1 = (1, 0), a2 = (1, 1) and "
       "a3 = (0, 1). (a) The point b = (2, 3) lies in the cone; dashed arrows go from the origin to 2 a2 = (2, 2) and "
       "on by a3 to b. (b) The point b = (1, -1) lies below the cone. A dashed segment joins b to its projection "
       "p = (1, 0), and an accent arrow y = (0, 1) stands on the horizontal line, left of the cone; the accent horizontal line "
       "<y, z> = 0 has the cone above it and b below it.")


def base(c, pos1="below"):
    c.view(*BOX)
    c.region(QUAD, color="muted", k=0.88)
    c.arrow((0, 0), A[0], label="a_1", pos=pos1)
    c.arrow((0, 0), A[1], label="a_2", pos="right")
    c.arrow((0, 0), A[2], label="a_3", pos="left")


@figure("c4-cvxs-farkas", size=(FULL, 2.4), panels=2, alt=ALT)
def farkas(a, b):
    base(a)
    a.arrow((0, 0), (2, 2), color="muted", width=0.7, dash="dashed")
    a.arrow((2, 2), B1, color="muted", width=0.7, dash="dashed")
    a.point(B1, label="b", pos="right", color="accent")
    a.label((1.2, 1.6), r"2a_2", pos="left", size="footnotesize", color="muted")
    a.caption = r"$b = 2a_2 + a_3$, so $x = (0, 2, 1) \ge 0$"
    base(b, "above")
    b.segment((BOX[0], 0), (BOX[1], 0), color="accent", width=1.0)
    b.segment(B2, P, color="ink", width=0.6, dash="dashed")
    b.point(P, label="p", pos="below right")
    b.point(B2, label="b", pos="right", color="accent")
    b.arrow((-0.5, 0), (-0.5 + Y[0], Y[1]), color="accent", width=1.2, label="y", pos="left")
    b.label((2.4, 0), r"\langle y, z \rangle = 0", pos="below", color="accent", size="footnotesize")
    b.caption = r"$A^{\mathsf T} y = (0, 1, 1) \ge 0$, $\langle b, y \rangle = -1$"
