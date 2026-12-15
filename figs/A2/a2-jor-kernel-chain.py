"""A2, Chapter 6, fig:jor-kernel-chain. The dimension of ker (A - lambda I)^k against k for two matrices.

The first matrix is A of ex:jor-four with lambda = 2, the second is B of ex:jor-three with lambda = 3. The method:
the program computes the ranks of the powers exactly with fractions and plots n - rank.
"""

from fractions import Fraction

from mhb.figlib import WIDE, figure

A = [[2, -1, 0, 0], [-1, 2, 1, 0], [0, -1, 2, 0], [-1, -2, 1, 2]]
B = [[3, 1, 0], [0, 3, 0], [1, 1, 2]]


def rank(m):
    m = [[Fraction(x) for x in row] for row in m]
    r = 0
    for col in range(len(m[0])):
        piv = next((i for i in range(r, len(m)) if m[i][col] != 0), None)
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        for i in range(len(m)):
            if i != r and m[i][col] != 0:
                f = m[i][col] / m[r][col]
                m[i] = [x - f * y for x, y in zip(m[i], m[r])]
        r += 1
    return r


def mul(p, q):
    return [[sum(p[i][k] * q[k][j] for k in range(len(q))) for j in range(len(q[0]))] for i in range(len(p))]


def kernel_dims(a, lam, kmax):
    n = len(a)
    s = [[a[i][j] - (lam if i == j else 0) for j in range(n)] for i in range(n)]
    p = [[int(i == j) for j in range(n)] for i in range(n)]
    out = []
    for _ in range(kmax + 1):
        out.append(n - rank(p))
        p = mul(p, s)
    return out


DA = kernel_dims(A, 2, 4)
DB = kernel_dims(B, 3, 3)
assert DA == [0, 2, 3, 4, 4] and DB == [0, 1, 2, 2]

ALT = ("A graph with k from 0 to 4 across and the dimension from 0 to 4 up. The first broken line, for the 4 by 4 "
       "matrix, goes through 0, 2, 3, 4, 4. The second, for the 3 by 3 matrix, goes through 0, 1, 2, 2. Both rise "
       "with steps that do not grow, and then stay flat.")


@figure("a2-jor-kernel-chain", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def kernel_chain(c):
    c.axes(0, 4.3, 0, 4.4, xlabel="k", ylabel=r"\dim\ker", xticks=[1, 2, 3, 4], yticks=[1, 2, 3, 4], grid=True)
    for dims, col, name in ((DA, "series1", r"A,\ \lambda = 2"), (DB, "series2", r"B,\ \lambda = 3")):
        pts = list(enumerate(dims))
        c.curve(pts, color=col)
        for p in pts:
            c.point(p, color=col)
        c.label(pts[-1], name, pos="right", color=col, gap=5)
