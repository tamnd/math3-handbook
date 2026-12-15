"""A2, Chapter 5, fig:minp-cayley-hamilton-2x2. The telescoping sum in the proof of Cayley-Hamilton for n = 2.

A = [[1, 2], [3, 4]], chi(x) = x^2 - 5x - 2. adj(xI - A) = B_1 x + B_0 with B_1 = I and B_0 = [[-4, 2], [3, -1]].
Comparing coefficients in (xI - A)(B_1 x + B_0) = chi(x) I gives -A B_0 = -2I, B_0 - A B_1 = -5I and B_1 = I. The
rows multiply these by I, A and A^2. The terms in one column cancel, and the right sides add to A^2 - 5A - 2I. The
method: the program computes each product with fractions and checks each row and the sum.
"""

from fractions import Fraction as Fr

from mhb.figlib import WIDE, figure, style


def mul(p, q):
    return [[sum(p[i][k] * q[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


def lin(*terms):
    return [[sum(c * m[i][j] for c, m in terms) for j in range(2)] for i in range(2)]


I = [[Fr(1), Fr(0)], [Fr(0), Fr(1)]]
Z = lin((0, I))
A = [[Fr(1), Fr(2)], [Fr(3), Fr(4)]]
A2 = mul(A, A)
B1, B0 = I, [[Fr(-4), Fr(2)], [Fr(3), Fr(-1)]]
assert B0 == lin((1, A), (-5, I))                           # B_0 = A - 5I
assert lin((-1, mul(A, B0))) == lin((-2, I))                # row x^0
assert mul(A, lin((1, B0), (-1, mul(A, B1)))) == lin((-5, A))   # row x^1 times A
assert mul(A2, B1) == A2                                    # row x^2 times A^2
assert lin((1, A2), (-5, A), (-2, I)) == Z                  # the sum: chi(A) = 0

ROWS = [("x^0 \\cdot I", "-AB_0", "", "-2I"), ("x^1 \\cdot A", "AB_0", "-A^2 B_1", "-5A"),
        ("x^2 \\cdot A^2", "", "A^2 B_1", "A^2")]
X = (0.0, 1.8, 3.4, 5.4)

ALT = ("Three rows of terms and a sum row. Row x^0 times I: minus A B_0 equals minus 2I. Row x^1 times A: A B_0 "
       "minus A squared B_1 equals minus 5A. Row x^2 times A squared: A squared B_1 equals A squared. Dashed lines "
       "join the terms that cancel. Under a rule, the sum: 0 equals A squared minus 5A minus 2I.")


@figure("a2-minp-cayley-hamilton-2x2", size=(WIDE, 2.0), alt=ALT)
def cayley_hamilton(c):
    for r, (tag, t1, t2, rhs) in enumerate(ROWS):
        y = -0.6 * r
        c.label((X[0], y), tag, pos="center", color="muted")
        if t1:
            c.label((X[1], y), t1, pos="center")
        if t2:
            c.label((X[2], y), t2, pos="center")
        c.label((X[3] - 0.5, y), "=", pos="center")
        c.label((X[3] + 0.4, y), rhs, pos="center", color="accent")
    c.segment((X[1], -0.15), (X[1], -0.45), color="muted", width=style.CTRL, dash="dashed")
    c.segment((X[2], -0.75), (X[2], -1.05), color="muted", width=style.CTRL, dash="dashed")
    c.segment((X[1] - 0.7, -1.5), (X[3] + 1.3, -1.5), color="ink", width=style.AXIS)
    c.label((X[1] + 0.8, -1.85), "0", pos="center")
    c.label((X[3] - 0.5, -1.85), "=", pos="center")
    c.label((X[3] + 0.6, -1.85), "A^2 - 5A - 2I", pos="center", color="accent")
    c.label((X[0], -1.85), "\\text{sum}", pos="center", color="muted")
