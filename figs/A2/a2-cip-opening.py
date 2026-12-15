"""A2, Chapter 8, fig:cip-opening. The eight columns of the Fourier matrix of order 8 as arrows that turn.

Row k shows the vector f_k of C^8: its entry j is exp(2 pi i jk/8)/sqrt 8, drawn as an arrow in a small circle, the
complex plane of that entry. Along row k the arrow turns by k/8 of a full turn at each step. Row 0 stands still,
row 1 turns slowly to the left, row 4 flips, and row 7 turns slowly to the right. The method: the program builds the
matrix with numpy, checks that its columns are orthonormal for the inner product <u, v> = sum conj(u_j) v_j, and
checks that row 8 - k is the conjugate of row k.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

N = 8
J = np.arange(N)
U = np.exp(2j * np.pi * np.outer(J, J) / N) / np.sqrt(N)
assert np.allclose(U.conj().T @ U, np.eye(N))
for k in range(1, N):
    assert np.allclose(U[:, N - k], U[:, k].conj())

ALT = ("An 8 by 8 table of small circles. Each circle holds an arrow. In the top row all arrows point right. In the "
       "next row the arrow turns an eighth of a turn to the left from one circle to the next, in the row after that "
       "a quarter turn, and so on. In the middle row the arrows point right and left in turn. The bottom row turns "
       "an eighth of a turn to the right at each step.")

R = 0.36      # the radius of a circle
STEP = 0.95   # the distance between centres


@figure("a2-cip-opening", size=(FULL, 3.3), alt=ALT)
def opening(cv):
    for k in range(N):
        y = -k * STEP
        cv.label((-0.75, y), f"f_{k}", pos="center")
        for j in range(N):
            x = j * STEP
            cv.circle((x, y), R, color="light", width=style.CONSTR)
            z = U[j, k] * np.sqrt(N) * R * 0.92
            cv.arrow((x, y), (x + z.real, y + z.imag), color="accent" if k in (1, N - 1) else "ink",
                     width=style.VECTOR)
    for j in range(N):
        cv.label((j * STEP, 0.62), f"j = {j}" if j == 0 else f"{j}", pos="center", size="footnotesize")
