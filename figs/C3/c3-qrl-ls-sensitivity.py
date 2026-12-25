"""C3, Chapter 4, fig:qrl-ls-sensitivity. The relative error of the least squares solution by Householder QR and
by the normal equations, for m = 40, n = 10, ||A||_2 = 1, ||x||_2 = 1 and kappa_2(A) = 10, ..., 10^9, with a
residual of norm 10^-10 (a) and 1 (b).

The points are the values that TestLeastSquares of examples/C3/qr prints, copied below as GO; None marks a failure
of Cholesky. The program checks the claims of the caption on them. In (a) QR stays within a factor of 100 of u kappa and
the normal equations within a factor of 100 of u kappa^2 while they succeed. In (b) both stay between
u kappa^2 / 1000 and 100 u kappa^2. Cholesky fails only at kappa = 10^9. It then repeats the experiment with its own problems from
numpy's default_rng(2), and checks the bounds of QR and the failure of Cholesky at 10^9 or the error above 0.01
there."""

import math

import numpy as np

from _c3 import U, logaxes
from _qrl import ls_normal, ls_qr, with_cond
from mhb.figlib import FULL, figure

GO = {  # rho: {e: (QR, normal)}
    1e-10: {1: (1.1e-15, 3.7e-15), 2: (2.3e-15, 1.8e-13), 3: (1.4e-14, 4.7e-11), 4: (4.2e-14, 2.5e-10),
            5: (4.4e-13, 5.5e-08), 6: (4.0e-12, 1.3e-05), 7: (4.5e-11, 6.0e-03), 8: (8.4e-10, 2.0e-01),
            9: (1.5e-08, None)},
    1.0: {1: (3.5e-15, 7.3e-15), 2: (2.9e-14, 3.9e-13), 3: (1.5e-11, 1.9e-11), 4: (9.7e-10, 1.8e-09),
          5: (2.3e-08, 1.3e-07), 6: (2.1e-06, 1.1e-05), 7: (2.2e-03, 5.8e-03), 8: (7.7e-03, 1.5e-01),
          9: (1.3e+01, None)},
}
for e in range(1, 10):
    k = 10.0 ** e
    q, nm = GO[1e-10][e]
    assert U * k / 100 < q < 100 * U * k, (e, q)
    assert (nm is None) == (e == 9)
    if nm is not None:
        assert U * k * k / 100 < nm < 100 * U * k * k, (e, nm)
    q, nm = GO[1.0][e]
    assert U * k * k / 1000 < q < 100 * U * k * k, (e, q)
    assert (nm is None) == (e == 9)
    if nm is not None:
        assert U * k * k / 1000 < nm < 100 * U * k * k, (e, nm)

rng = np.random.default_rng(2)
for rho in (1e-10, 1.0):
    for e in range(1, 10):
        k = 10.0 ** e
        A, P = with_cond(40, 10, k, rng)
        x = rng.standard_normal(10)
        x /= np.linalg.norm(x)
        z = P @ rng.standard_normal(30)
        b = A @ x + rho * z / np.linalg.norm(z)
        eq = np.linalg.norm(ls_qr(A, b) - x)
        assert eq < 100 * U * (k + k * k * rho), (rho, e, eq)
        xn = ls_normal(A, b)
        if e == 9:
            assert xn is None or np.linalg.norm(xn - x) > 0.01

ALT = ("Two plots of the relative error against kappa from 10 to 10 to the 9, both on scales of powers of ten, with "
       "grey lines for u kappa and u kappa squared. (a) Residual 10 to the -10: the black dots of QR rise, mostly "
       "below the line u kappa, to about 10 to the -8; the accent dots of the normal equations rise along u kappa "
       "squared to 0.2 at kappa = 10 to the 8, and there is no accent dot at 10 to the 9. (b) Residual 1: the black "
       "and accent dots both rise along u kappa squared; QR reaches 13 at 10 to the 9, and again there is no accent "
       "dot at 10 to the 9.")


@figure("c3-qrl-ls-sensitivity", size=(FULL, 2.5), panels=2, aspect="auto", alt=ALT)
def sensitivity(a, b):
    lu = math.log10(U)
    for cv, rho, cap in ((a, 1e-10, r"$\lVert r \rVert_2 = 10^{-10}$"), (b, 1.0, r"$\lVert r \rVert_2 = 1$")):
        logaxes(cv, 0.5, 9.5, -16, 2, xlabel=r"\kappa_2", ylabel=r"\text{error}", xticks=[1, 3, 5, 7, 9],
                yticks=[-16, -12, -8, -4, 0])
        cv.curve([(0.5, lu + 0.5), (9.5, lu + 9.5)], color="muted", width=0.6)
        cv.label((9.5, lu + 9.5), r"u \kappa", pos="above left", size="footnotesize", color="muted", gap=3)
        cv.curve([(0.5, lu + 1), (8.5, lu + 17)], color="muted", width=0.6)
        cv.label((8.5, lu + 17), r"u \kappa^{2}", pos="left", size="footnotesize", color="muted", gap=4)
        for e, (q, nm) in GO[rho].items():
            if nm is not None:
                cv.point((e, math.log10(nm)), r=1.7, color="accent")
            cv.point((e, math.log10(q)), r=1.5, color="ink")
        cv.caption = cap
