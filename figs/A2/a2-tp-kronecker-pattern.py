"""A2, Chapter 11, fig:tp-kronecker-pattern. The Kronecker product A (x) B is the block matrix with blocks a_ij B.

A = [[1, 2], [3, 4]] and B = [[0, 1], [1, 0]]. The program computes A (x) B with tpkit.kron, checks it against the
table of Section 11.4 and against the rule (A (x) B)[(i,k), (j,l)] = a_ij b_kl in the lexicographic order, and draws
the four blocks a_ij B with a heavy outline.
"""

from tpkit import by_size, kron, table

from mhb.figlib import FULL, figure, style

A = [[1, 2], [3, 4]]
B = [[0, 1], [1, 0]]
K = kron(A, B)
assert K == [[0, 1, 0, 2], [1, 0, 2, 0], [0, 3, 0, 4], [3, 0, 4, 0]]
assert all(K[2 * i + k][2 * j + l] == A[i][j] * B[k][l] for i in range(2) for j in range(2) for k in range(2)
           for l in range(2))

ALT = ("Three tables. A is the two by two table 1 2, 3 4. B is the two by two table 0 1, 1 0. Their Kronecker product is "
       "the four by four table with rows 0 1 0 2, 1 0 2 0, 0 3 0 4, 3 0 4 0. Heavy lines cut it into four blocks of "
       "size two by two, and the block in place (i, j) is the entry a_ij of A times B.")


@figure("a2-tp-kronecker-pattern", size=(FULL, 1.75), alt=ALT)
def kronecker_pattern(c):
    table(c, A, 0, 0.5, fill=by_size(4), size="footnotesize")
    c.label((1, 0.95), "A", pos="above")
    c.label((2.6, -0.5), r"\otimes", pos="center")
    table(c, B, 3.2, 0.5, fill=by_size(4), size="footnotesize")
    c.label((4.2, 0.95), "B", pos="above")
    c.label((5.8, -0.5), "=", pos="center")
    x0, y0 = 6.6, 1.5
    table(c, K, x0, y0, fill=by_size(4), size="footnotesize")
    for i in range(2):
        for j in range(2):
            x, y = x0 + 2 * j, y0 - 2 * i
            c.polygon([(x, y), (x + 2, y), (x + 2, y - 2), (x, y - 2)], color="accent", width=style.CURVE)
            where = (x + 1, y + 0.05) if i == 0 else (x + 1, y - 2.05)
            c.label(where, f"a_{{{i + 1}{j + 1}}} B", pos="above" if i == 0 else "below", color="accent",
                    size="footnotesize")
    c.label((x0 + 4.1, y0 - 2), r"A \otimes B", pos="right")
