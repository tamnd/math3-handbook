"""A1, Chapter 10, fig:qr-columns. The shapes in A = QR, and why R is upper triangular.

The method: a 5 by 3 matrix A, its 5 by 3 factor Q with orthonormal columns and its 3 by 3 factor R. Column 2 of A
(accent) is a combination of columns 1 and 2 of Q only, with the weights r12 and r22 from column 2 of R (accent);
the entries below the diagonal of R are 0. The program runs Gram-Schmidt on a random 5 by 3 matrix with a fixed seed
and checks these facts: R is upper triangular, A = QR, and column 2 of A equals r12 q1 + r22 q2.
"""

import numpy as np

from mhb.figlib import WIDE, figure

RNG = np.random.default_rng(10)
A = RNG.standard_normal((5, 3))
Q, R = np.zeros((5, 3)), np.zeros((3, 3))
for j in range(3):
    v = A[:, j].copy()
    for i in range(j):
        R[i, j] = Q[:, i] @ v
        v -= R[i, j] * Q[:, i]
    R[j, j] = np.linalg.norm(v)
    Q[:, j] = v / R[j, j]
assert np.allclose(np.tril(R, -1), 0) and np.allclose(Q @ R, A) and np.allclose(Q.T @ Q, np.eye(3))
assert np.allclose(A[:, 1], R[0, 1] * Q[:, 0] + R[1, 1] * Q[:, 1])
S = 0.42                                                  # the side of one cell
ALT = ("Three blocks of cells: a tall block A of 5 rows and 3 columns, an equals sign, a tall block Q of the same "
       "shape, and a square block R of 3 by 3 with zeros below its diagonal. Column 2 of A, columns 1 and 2 of Q and "
       "the top two entries of column 2 of R are shaded.")


def block(c, x0, rows, cols, name, shade, heads=(), zeros=False, entries=None, top=5 * S):
    for i in range(rows):
        for j in range(cols):
            x, y = x0 + j * S, top - (i + 1) * S
            cell = [(x, y), (x + S, y), (x + S, y + S), (x, y + S)]
            if shade(i, j):
                c.region(cell, color="accent", k=0.7)
            elif not (zeros and i > j):
                c.region(cell, color="muted", k=0.92)
            if zeros and i > j:
                c.text((x + S / 2, y + S / 2), "0", size="footnotesize", color="muted")
            elif entries:
                c.label((x + S / 2, y + S / 2), entries(i, j), pos="center", size="scriptsize")
    c.polygon([(x0, top - rows * S), (x0 + cols * S, top - rows * S), (x0 + cols * S, top), (x0, top)],
              color="ink", width=0.6)
    for j in range(1, cols):
        c.segment((x0 + j * S, top - rows * S), (x0 + j * S, top), color="muted", width=0.3)
    for i in range(1, rows):
        c.segment((x0, top - i * S), (x0 + cols * S, top - i * S), color="light", width=0.3)
    for j, head in enumerate(heads):
        if head:
            c.label((x0 + (j + 0.5) * S, top), head, pos="above", size="footnotesize")
    c.label((x0 + cols * S / 2, top - rows * S), name, pos="below")


@figure("a1-qr-columns", size=(WIDE, 1.7), alt=ALT)
def qr_columns(c):
    block(c, 0, 5, 3, r"A \; (m \times n)", lambda i, j: j == 1, heads=(r"\mathbf{a}_1", r"\mathbf{a}_2",
          r"\mathbf{a}_3"))
    c.text((3 * S + 0.3, 2.5 * S), "$=$")
    block(c, 3 * S + 0.6, 5, 3, r"Q \; (m \times n)", lambda i, j: j <= 1, heads=(r"\mathbf{q}_1", r"\mathbf{q}_2",
          r"\mathbf{q}_3"))
    block(c, 6 * S + 0.85, 3, 3, r"R \; (n \times n)", lambda i, j: j == 1 and i <= 1, zeros=True,
          entries=lambda i, j: f"r_{{{i + 1}{j + 1}}}")
