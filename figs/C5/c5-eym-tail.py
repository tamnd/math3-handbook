"""C5, Chapter 3, fig:eym-tail. The errors of the truncated SVD A_k of the centred digits A = X_c for k = 0 to 40: the
Frobenius norm ||A - A_k||_F and the 2-norm ||A - A_k||_2, computed from the matrix A - A_k (dots), and the
tails (sum_{j > k} sigma_j^2)^{1/2} and sigma_{k + 1} (curves). The program checks that they agree to 1e-9 relative,
and the values 1355.57, 991.19, 751.79 and 477.71 of the Frobenius error and 542.25, 325.82, 226.32 and 138.58 of
the 2-norm error at k = 1, 5, 10 and 20. At k = 13 it checks the 2-norm, Frobenius and nuclear errors 195.70,
652.35 and 3696.86 against the tails, the nuclear norm 8175.50 of A, the relative errors 0.3451, 0.4440 and
0.4522 in the three norms, and the Ky Fan 2-norm error 373.68. The ALT text quotes the errors 159.6 and 64 at k = 40."""

import numpy as np

from _eym import digits, pca
from mhb.figlib import WIDE, figure

X, _ = digits()
M, _, _, _, S = pca(X)
Xc = X - M
U, s, Vt = np.linalg.svd(Xc, full_matrices=False)
assert np.allclose(s, S)
KS = range(0, 41)
FRO, TWO = [], []
for k in KS:
    E = Xc - (U[:, :k] * s[:k]) @ Vt[:k]
    FRO.append(np.linalg.norm(E))
    TWO.append(np.linalg.norm(E, 2))
TF = [np.sqrt((s[k:] ** 2).sum()) for k in KS]
T2 = [s[k] for k in KS]
assert np.allclose(FRO, TF, rtol=1e-9) and np.allclose(TWO, T2, rtol=1e-9)
assert np.allclose([FRO[k] for k in (1, 5, 10, 20)], [1355.57, 991.19, 751.79, 477.71], atol=0.005)
assert np.allclose([TWO[k] for k in (1, 5, 10, 20)], [542.25, 325.82, 226.32, 138.58], atol=0.005)
assert abs(FRO[0] - 1469.37) < 0.005
assert round(FRO[40], 1) == 159.6 and round(TWO[40]) == 64 and round(TWO[0]) == 567
# The check of the text at k = 13: the three norms of A - A_13 and the tails sigma_14, the root of the sum of
# squares and the sum of sigma_14, sigma_15, and so on.
E13 = np.linalg.svd(Xc - (U[:, :13] * s[:13]) @ Vt[:13], compute_uv=False)
assert np.allclose([E13[0], np.sqrt((E13 ** 2).sum()), E13.sum()], [195.70, 652.35, 3696.86], atol=0.005)
assert np.allclose([s[13], np.sqrt((s[13:] ** 2).sum()), s[13:].sum()], [195.70, 652.35, 3696.86], atol=0.005)
assert round(s[0], 2) == 567.01 and round(np.sqrt((s[13:] ** 2).sum()) / FRO[0], 4) == 0.4440
# The solution of the compute exercise: the nuclear norm of A, the three relative errors at k = 13, and the
# Ky Fan 2-norm error sigma_14 + sigma_15.
assert round(s.sum(), 2) == 8175.50
REL13 = [s[13] / s[0], np.sqrt((s[13:] ** 2).sum() / (s ** 2).sum()), s[13:].sum() / s.sum()]
assert [round(r, 4) for r in REL13] == [0.3451, 0.4440, 0.4522]
assert round(s[13] + s[14], 2) == 373.68

ALT = ("A plot of two falling curves against k from 0 to 40, each with dots on it. The upper curve, the Frobenius "
       "error, starts at 1469 and falls to about 160. The lower curve, the 2-norm error, starts at 567 and falls to "
       "about 64. Every dot, an error computed from the matrix, lies on its curve, the tail of the singular values.")


@figure("c5-eym-tail", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def tail(c):
    c.axes(0, 41, 0, 1500, xlabel=r"k", ylabel="", xticks=[10, 20, 30, 40], yticks=[500, 1000, 1500], over=1)
    c.curve([(k, v) for k, v in zip(KS, TF)], color="series1")
    c.curve([(k, v) for k, v in zip(KS, T2)], color="series2")
    for k in range(0, 41, 2):
        c.point((k, FRO[k]), color="series1", r=1.2)
        c.point((k, TWO[k]), color="series2", r=1.2, hollow=True)
    c.label((14, TF[14]), r"\lVert A - A_k \rVert_F", pos="above right", color="series1", size="footnotesize")
    c.label((14, T2[14]), r"\lVert A - A_k \rVert_2", pos="above right", color="series2", size="footnotesize")
