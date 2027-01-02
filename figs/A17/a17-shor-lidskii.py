"""A17, Chapter 4, fig:shor-lidskii. The eigenvalues of A + sE for s in [0, 1], where A is the tridiagonal matrix
with 2 on the diagonal and 1 next to it, and E = e_1 e_1^T.

The method: the program checks the eigenvalues 2 + sqrt 2, 2, 2 - sqrt 2 of A, that the eigenvalues of A + E are the
roots of t^3 - 7t^2 + 14t - 7 and agree with the eight digits of the text, and that at each of 201 values of s the
changes lambda_i(A + sE) - lambda_i(A) lie in [0, s] and add up to s, so that they are majorized by (s, 0, 0).
"""

import numpy as np

from mhb.figlib import FULL, figure

A = np.array([[2, 1, 0], [1, 2, 1], [0, 1, 2]], float)
E = np.zeros((3, 3))
E[0, 0] = 1.0
LA = np.linalg.eigvalsh(A)[::-1]
assert np.allclose(LA, [2 + np.sqrt(2), 2, 2 - np.sqrt(2)])
L1 = np.linalg.eigvalsh(A + E)[::-1]
assert np.allclose(np.sort(np.roots([1, -7, 14, -7]).real)[::-1], L1)
assert np.allclose(np.round(L1, 8), [3.80193774, 2.44504187, 0.75302040])
assert np.allclose(np.round(L1 - LA, 8), [0.38772417, 0.44504187, 0.16723396])

SS = np.linspace(0, 1, 201)
CURVES = np.array([np.linalg.eigvalsh(A + s * E)[::-1] for s in SS])
for s, lam in zip(SS, CURVES):
    ch = lam - LA
    assert np.all(ch >= -1e-12) and np.all(ch <= s + 1e-12) and np.isclose(ch.sum(), s)

ALT = ("A graph with s from 0 to 1 on the horizontal axis. Three rising curves start at 3.41, 2 and 0.59 and end at "
       "3.80, 2.45 and 0.75. Three dashed lines of slope 1 start at the same three points and end 1 higher. Each "
       "curve stays below its dashed line.")


@figure("a17-shor-lidskii", size=(FULL, 2.6), aspect="auto", alt=ALT)
def lidskii(cv):
    cv.axes(0, 1.08, 0, 4.6, xlabel="s", ylabel=r"\lambda", xticks=[0.5, 1], yticks=[1, 2, 3, 4], over=0.12)
    for i in range(3):
        cv.curve(np.c_[SS, CURVES[:, i]], color="accent")
        cv.segment((0, LA[i]), (1, LA[i] + 1), color="muted", dash="dashed")
        cv.label((1, CURVES[-1, i]), rf"\lambda_{i + 1}", pos="right", size="footnotesize")
