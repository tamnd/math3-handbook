"""C3, Chapter 6, fig:ept-weyl. The symmetric matrix A = Q diag(1, 2.2, 3, 4.5, 6, 7) Q^T of order 6, where Q is
the Q factor of lcg(36, 21) as a 6 by 6 matrix, and the symmetric E = F + F^T for F from lcg(36, 22), scaled to
||E||_2 = 0.3. By Weyl's theorem each lambda_i(A + E) lies in the interval lambda_i(A) +- 0.3. The program checks
this; the largest move is 0.21. It also checks the Hoffman-Wielandt theorem: the root of the sum of the squared
moves is 0.27, below ||E||_F = 0.49."""

import numpy as np

from _ept import lcg_matrix
from mhb.figlib import WIDE, figure

LAM = np.array([1, 2.2, 3, 4.5, 6, 7])
Q, _ = np.linalg.qr(lcg_matrix(6, 6, 21))
A = Q @ np.diag(LAM) @ Q.T
F = lcg_matrix(6, 6, 22)
E = F + F.T
E *= 0.3 / np.linalg.norm(E, 2)
assert np.allclose(np.linalg.eigvalsh(A), LAM)
MU = np.linalg.eigvalsh(A + E)
D = MU - LAM
assert np.all(np.abs(D) <= 0.3) and 0.205 < np.abs(D).max() < 0.21
assert 0.26 < np.linalg.norm(D) < 0.27 and 0.48 < np.linalg.norm(E) < 0.49

ALT = ("Two horizontal rows over the real line from 0.5 to 7.5. The upper row has six black dots at 1, 2.2, 3, "
       "4.5, 6 and 7, the eigenvalues of A. The lower row has six grey bars of length 0.6 centred at the same "
       "points, and in each bar an accent dot, the eigenvalue of A + E; the dot at 2.2 has moved to 1.99, the "
       "farthest.")


@figure("c3-ept-weyl", size=(WIDE, 1.3), aspect="auto", alt=ALT)
def weyl(c):
    c.axes(0.4, 7.6, 0, 1, xlabel="", ylabel="", xticks=[1, 2, 3, 4, 5, 6, 7], yticks=[], origin=(0.4, 0),
           zero="", grid=False, over=0.2)
    for lam, mu in zip(LAM, MU):
        c.point((lam, 0.75), r=1.2, color="ink")
        c.segment((lam - 0.3, 0.3), (lam + 0.3, 0.3), color="muted", width=2.5)
        c.point((mu, 0.3), r=1.2, color="accent")
    c.text((7.6, 0.75), r"$A$", pos="right", size="footnotesize")
    c.text((7.6, 0.3), r"$A + E$", pos="right", size="footnotesize")
