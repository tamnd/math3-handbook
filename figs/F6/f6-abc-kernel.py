"""F6, Chapter 9, fig:abc-kernel. The kernel and the cokernel of the integer matrix A with the rows (2, 4, 4) and (-6, 6, 12), as a map Z^3 → Z^2, by its Smith normal form.

(a) Invertible integer matrices P and Q with P A Q = D, where D has the diagonal entries 2 and 6 and a zero third
column. (b) The exact sequence 0 → Z → Z^3 → Z^2 → Z/2 ⊕ Z/6 → 0. The third column (-2, 4, -3) of Q spans the kernel,
and the diagonal of D gives the cokernel. The program checks P A Q = D, det P = 1 and det Q = -1. It checks that A k =
0 and that the entries of k have gcd 1, and that Z^2 / A Z^3 has 12 classes, the gcd of the 2 × 2 minors 36, 48 and 24
of A.
"""

from itertools import combinations, product
from math import gcd

from mhb.figlib import FULL, figure

from _f6 import Diagram

A = [[2, 4, 4], [-6, 6, 12]]
P = [[1, 0], [3, 1]]
Q = [[1, 0, -2], [0, -1, 4], [0, 1, -3]]
D = [[2, 0, 0], [0, 6, 0]]


def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]


def det(m):
    if len(m) == 1:
        return m[0][0]
    return sum((-1) ** j * m[0][j] * det([r[:j] + r[j + 1:] for r in m[1:]]) for j in range(len(m)))


assert mul(mul(P, A), Q) == D
assert det(P) == 1 and det(Q) == -1
k = [Q[i][2] for i in range(3)]
assert k == [-2, 4, -3] and mul(A, [[x] for x in k]) == [[0], [0]]
assert gcd(gcd(k[0], k[1]), k[2]) == 1
minors = [A[0][i] * A[1][j] - A[0][j] * A[1][i] for i, j in combinations(range(3), 2)]
assert minors == [36, 48, 24] and gcd(gcd(*minors[:2]), minors[2]) == 12
# v ↦ (P v mod 2, P v mod 6) kills the columns of A and takes 12 values: Z^2 / A Z^3 ≅ Z/2 ⊕ Z/6
cls = lambda v: ((P[0][0] * v[0] + P[0][1] * v[1]) % 2, (P[1][0] * v[0] + P[1][1] * v[1]) % 6)
assert all(cls((A[0][j], A[1][j])) == (0, 0) for j in range(3))
assert len({cls(v) for v in product(range(12), repeat=2)}) == 12 == 2 * 6

ALT = ("Left: the matrix equation P A Q = D with the 2 by 2 matrix P, the 2 by 3 matrix A, the 3 by 3 matrix Q and the "
       "2 by 3 matrix D with diagonal 2 and 6. Right: the row 0, Z, Z cubed, Z squared, Z/2 plus Z/6, 0 with the arrows "
       "k, A and q, and the formula of k below.")


def sm(rows):
    return r"\left(\begin{smallmatrix}" + r" \\ ".join(" & ".join(str(x) for x in r) for r in rows) + \
        r"\end{smallmatrix}\right)"


@figure("f6-abc-kernel", size=(FULL, 1.6), panels=2, alt=ALT)
def kernel(a, b):
    a.label((0.0, 0.0), sm(P) + sm(A) + sm(Q) + " = " + sm(D), size="footnotesize", pos="center", box=(5.6, 0.9))
    a.label((0.0, -0.7), r"P A Q = D", size="footnotesize", pos="center")
    a.caption = "the Smith normal form of $A$"
    d = Diagram(b, size="footnotesize", label_size="scriptsize")
    xs = (0.0, 0.8, 1.8, 2.8, 4.25, 5.5)
    tex = ("0", r"\mathbb{Z}", r"\mathbb{Z}^3", r"\mathbb{Z}^2", r"\mathbb{Z}/2 \oplus \mathbb{Z}/6", "0")
    for i, (x, t) in enumerate(zip(xs, tex)):
        d.obj(str(i), (x, 0.4), t)
    for i, name in enumerate(("", "k", "A", "q", "")):
        d.arr(str(i), str(i + 1), name)
    b.label((2.6, -0.3), r"k(t) = (-2t, 4t, -3t)", size="scriptsize", pos="center")
    b.caption = "the kernel and the cokernel"
