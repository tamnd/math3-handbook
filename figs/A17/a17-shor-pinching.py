"""A17, Chapter 4, fig:shor-pinching. A pinching of a 4 by 4 matrix as the average of two unitary conjugates.

A = 2I + G, where G is the adjacency matrix of the cycle 1-2-4-3-1, W = diag(1, 1, -1, -1), and C(A) keeps the two
diagonal blocks of size 2. The method: the program checks that W is unitary, that (A + W A W^*)/2 is the block
diagonal part of A, that A has the eigenvalues 4, 2, 2, 0 with the four eigenvectors of the text, that C(A) has the
eigenvalues 3, 3, 1, 1, and that the partial sums of the second list are at most those of the first.
"""

import numpy as np

from mhb.figlib import FULL, figure

A = np.array([[2, 1, 1, 0], [1, 2, 0, 1], [1, 0, 2, 1], [0, 1, 1, 2]], float)
W = np.diag([1.0, 1.0, -1.0, -1.0])
assert np.allclose(W.T @ W, np.eye(4))
WAW = W @ A @ W.T
C = (A + WAW) / 2
BLOCK = np.zeros((4, 4), bool)
BLOCK[:2, :2] = BLOCK[2:, 2:] = True
assert np.allclose(C, np.where(BLOCK, A, 0))
for v, mu in [((1, 1, 1, 1), 4), ((1, -1, -1, 1), 0), ((1, 0, 0, -1), 2), ((0, 1, -1, 0), 2)]:
    assert np.allclose(A @ np.array(v, float), mu * np.array(v, float))
LA, LC = np.linalg.eigvalsh(A)[::-1], np.linalg.eigvalsh(C)[::-1]
assert np.allclose(LA, [4, 2, 2, 0]) and np.allclose(LC, [3, 3, 1, 1])
assert np.all(np.cumsum(LC) <= np.cumsum(LA) + 1e-12) and np.isclose(LC.sum(), LA.sum())

S = 0.42          # the side of a cell
STEP = 4 * S + 1.3

ALT = ("Three 4 by 4 matrices side by side, labeled A, W A W* and C(A) = (A + W A W*)/2. In each matrix the two 2 by 2 "
       "blocks on the diagonal are shaded and hold the entries 2, 1, 1, 2. Outside these blocks A has the entries "
       "1 and 0, W A W* has the entries -1 and 0, and C(A) has only zeros.")


def grid(cv, x0, M, name):
    for i in range(4):
        for j in range(4):
            a, b = x0 + j * S, (3 - i) * S
            box = [(a, b), (a + S, b), (a + S, b + S), (a, b + S)]
            if BLOCK[i, j]:
                cv.region(box, color="accent", k=0.8)
            cv.polygon(box, color="muted")
            v = int(round(M[i, j]))
            cv.label((a + S / 2, b + S / 2), str(v), pos="center", size="footnotesize")
    cv.label((x0 + 2 * S, -0.08), name, pos="below", size="footnotesize")


@figure("a17-shor-pinching", size=(FULL, 1.7), alt=ALT)
def pinching(cv):
    grid(cv, 0, A, "A")
    grid(cv, STEP, WAW, "WAW^*")
    grid(cv, 2 * STEP, C, r"\mathcal{C}(A) = \tfrac12 (A + WAW^*)")
