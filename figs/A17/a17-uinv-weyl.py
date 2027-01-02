"""A17, Chapter 5, fig:uinv-weyl. For a random real 8 x 8 matrix (numpy default_rng with seed 1) the partial sums of
log |lambda_i| and of log sigma_i, with the eigenvalues in decreasing order of modulus.

The method: the program computes the eigenvalues and the singular values with numpy, checks that no eigenvalue is 0,
that each partial sum of the logarithms of the moduli is at most the partial sum for the singular values (Weyl's
theorem), and that the two full sums agree with log |det A|.
"""

import numpy as np

from mhb.figlib import FULL, figure

RNG = np.random.default_rng(1)
A = RNG.standard_normal((8, 8))
LAM = np.sort(np.abs(np.linalg.eigvals(A)))[::-1]
SIG = np.linalg.svd(A, compute_uv=False)
assert LAM[-1] > 1e-8
L = np.cumsum(np.log(LAM))
G = np.cumsum(np.log(SIG))
assert np.all(L <= G + 1e-10)
assert np.isclose(L[-1], np.log(abs(np.linalg.det(A)))) and np.isclose(G[-1], L[-1])
assert np.all(G[:-1] - L[:-1] > 0.3)
K = np.arange(1, 9)

ALT = ("A graph with k from 1 to 8 on the horizontal axis. Two broken lines with dots at k = 1 to 8. The lower line, "
       "for the eigenvalues, rises from 0.74 to 3.84 at k = 6 and falls to 2.54 at k = 8. The upper line, for the "
       "singular values, rises from 1.55 to 5.05 at k = 6 and falls to the same value 2.54 at k = 8, where the two "
       "lines meet.")


@figure("a17-uinv-weyl", size=(FULL, 2.6), aspect="auto", alt=ALT)
def weyl(cv):
    cv.axes(0, 8.6, 0, 5.6, xlabel="k", ylabel="", xticks=list(K), yticks=[1, 2, 3, 4, 5], over=0.3)
    cv.polyline(np.c_[K, G], color="series2", dash="dashed", width=1.2)
    cv.polyline(np.c_[K, L], color="series1", width=1.2)
    for k in range(8):
        cv.point((K[k], G[k]), color="series2", hollow=True, r=2.0)
        cv.point((K[k], L[k]), color="series1", r=2.0)
    cv.label((3, G[2]), r"\textstyle\sum_{i \le k} \log \sigma_i", pos="above left", color="series2",
             size="footnotesize")
    cv.label((4, L[3]), r"\textstyle\sum_{i \le k} \log |\lambda_i|", pos="below right", color="series1",
             size="footnotesize")
