"""T2, Chapter 2, fig:nrmd-trace-form. The products of the basis 1, omega of Q(sqrt 5) and their traces.

An element x + y omega is a pair with omega^2 = omega + 1. The program computes the table of traces [[2, 1], [1, 3]] and
its determinant 5.
"""

from mhb.figlib import figure


def mul(p, q):
    return (p[0] * q[0] + p[1] * q[1], p[0] * q[1] + p[1] * q[0] + p[1] * q[1])


def tr(p):
    """The trace of the matrix of the multiplication by p."""
    return mul(p, (1, 0))[0] + mul(p, (0, 1))[1]


W = [(1, 0), (0, 1)]
PROD = [[mul(p, q) for q in W] for p in W]
TR = [[tr(z) for z in row] for row in PROD]
assert PROD == [[(1, 0), (0, 1)], [(0, 1), (1, 1)]] and TR == [[2, 1], [1, 3]]
assert TR[0][0] * TR[1][1] - TR[0][1] * TR[1][0] == 5
NAME = {(1, 0): "1", (0, 1): r"\omega", (1, 1): r"\omega + 1"}

ALT = ("Two tables with the rows and columns 1 and omega. Left, the products: 1, omega; omega, omega + 1. Right, the "
       "traces of these products: 2, 1; 1, 3. An arrow marked Tr leads from the left table to the right one.")


@figure("t2-nrmd-trace-form", size=(3.3, 1.45), alt=ALT)
def plot(c):
    for x0, cells in ((0.0, [[NAME[z] for z in row] for row in PROD]), (3.9, [[str(t) for t in row] for row in TR])):
        c.region([(x0, 0), (x0 + 2, 0), (x0 + 2, 2), (x0, 2)], color="accent")
        for i in range(3):
            c.segment((x0 + i, 0), (x0 + i, 2), color="ink", width=0.6)
            c.segment((x0, i), (x0 + 2, i), color="ink", width=0.6)
        for i in range(2):
            c.label((x0 + i + 0.5, 2.0), ("1", r"\omega")[i], pos="above", color="muted")
            c.label((x0, 1.5 - i), ("1", r"\omega")[i], pos="left", color="muted")
            for j in range(2):
                c.label((x0 + j + 0.5, 1.5 - i), cells[i][j], pos="center")
    c.arrow((2.2, 1), (3.3, 1), color="ink")
    c.label((2.75, 1), r"\operatorname{Tr}", pos="above", size="footnotesize")
