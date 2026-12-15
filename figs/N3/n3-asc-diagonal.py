"""N3, Chapter 10, fig:asc-diagonal.

The diagonal argument. Row k lists the indices of a subsequence S_k of S_(k-1), along which the values at the
points d_1, ..., d_k converge. Here S_k is the set of the indices n = 2^k j - 1 for j = 1, 2, 3, ..., so each row
is part of the row above. The diagonal takes the k-th index of row k: 1, 7, 23, 63, 159. From place k on, the
diagonal indices lie in S_k.

The method: the program builds the rows, checks that each row lies in the one above, and checks the diagonal and
that its terms from place k on lie in S_k.
"""

from mhb.figlib import FULL, figure

K, J = 5, 6
ROWS = [[2 ** k * j - 1 for j in range(1, J + 1)] for k in range(1, K + 1)]
DIAG = [ROWS[k][k] for k in range(K)]
assert DIAG == [1, 7, 23, 63, 159]
for k in range(1, K):
    assert all((n + 1) % 2 ** k == 0 for n in ROWS[k])
for k in range(K):
    assert all((n + 1) % 2 ** (k + 1) == 0 for n in DIAG[k:])
ALT = ("A table of five rows and six columns of indices. Row S_1 reads 1, 3, 5, 7, 9, 11; row S_2 reads 3, 7, 11, 15, "
       "19, 23; and so on, down to row S_5, which reads 31, 63, 95, 127, 159, 191. The entries 1, 7, 23, 63 and 159 "
       "on the diagonal are circled, and a line below the table lists them as the diagonal subsequence.")


@figure("n3-asc-diagonal", size=(FULL * 0.75, 2.2), aspect="auto", alt=ALT)
def diagonal(c):
    c.view(-0.9, 9.6, -6.6, 0.1)
    for k, row in enumerate(ROWS):
        y = -k - 0.6
        c.label((-0.2, y), f"S_{k + 1}", pos="left", size="footnotesize")
        for j, n in enumerate(row):
            c.label((j + 0.5, y), str(n), pos="center", size="footnotesize")
        c.label((J + 0.1, y), r"\cdots", pos="center", size="footnotesize")
        c.label((J + 0.7, y), rf"d_1, \dots, d_{k + 1}" if k else "d_1", pos="right", size="footnotesize")
        c.circle((k + 0.5, y), 0.36, color="accent", width=0.8)
    c.label((J + 0.7, 0), "converges at", pos="right", size="footnotesize", math=False)
    c.segment((-0.2, -5.25), (J + 0.4, -5.25), color="muted", width=0.4)
    c.label((-0.2, -5.9), "diagonal", pos="left", size="footnotesize", math=False)
    for j, n in enumerate(DIAG):
        c.label((j + 0.5, -5.9), str(n), pos="center", size="footnotesize", color="accent")
    c.label((J + 0.1, -5.9), r"\cdots", pos="center", size="footnotesize", color="accent")
    c.label((J + 0.7, -5.9), r"\text{converges at each } d_k", pos="right", size="footnotesize")
