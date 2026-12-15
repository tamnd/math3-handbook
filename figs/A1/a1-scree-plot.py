"""A1, Chapter 14, fig:scree-plot. The shares of the variance of the iris directions.

The bars are the shares lambda_k / (lambda_1 + ... + lambda_4) in percent, and the line through the dots is the running
total. (a) The covariance matrix of the raw data in cm: 92.5, 5.3, 1.7, 0.5. (b) The covariance matrix of the
standardized data, the correlation matrix R: 73.0, 22.9, 3.7, 0.5. The method: c14kit.pca computes the eigenvalues of
both matrices, and the program checks the rounded shares against the text.
"""

import numpy as np
from c14kit import iris, pca

from mhb.figlib import FULL, figure, style

X, _ = iris()
_, _, LR, _, _ = pca(X)
XS = (X - X.mean(axis=0)) / X.std(axis=0, ddof=1)
_, R, LS, _, _ = pca(XS)
assert np.allclose(np.diag(R), 1) and np.isclose(LS.sum(), 4)
SHARES = [100 * LR / LR.sum(), 100 * LS / LS.sum()]
assert np.allclose(np.round(SHARES[0], 1), [92.5, 5.3, 1.7, 0.5])
assert np.allclose(np.round(SHARES[1], 1), [73.0, 22.9, 3.7, 0.5])
ALT = ("Two bar charts of four bars each, with a rising line of the running total. Left, raw data: one tall bar of "
       "92.5 percent and three short bars. Right, standardized data: bars of 73.0, 22.9, 3.7 and 0.5 percent.")


@figure("a1-scree-plot", size=(FULL, 2.3), panels=2, aspect="auto", alt=ALT)
def scree(a, b):
    for c, sh, name in ((a, SHARES[0], "raw data"), (b, SHARES[1], "standardized data")):
        c.view(-0.1, 5.0, -12, 112)
        c.axes(0, 4.6, 0, 100, xlabel="k", ylabel=r"\%", xticks=[1, 2, 3, 4], yticks=[0, 25, 50, 75, 100],
               grid=True, over=0.25)
        for k, s in enumerate(sh, start=1):
            c.region([(k - 0.3, 0), (k + 0.3, 0), (k + 0.3, s), (k - 0.3, s)], color="accent",
                     k=style.REGION_STRONG, edge="accent")
            c.label((k, s - 9 if s > 50 else s), f"{s:.1f}", pos="center" if s > 50 else "above",
                    size="footnotesize", gap=2)
        run = np.cumsum(sh)
        c.path([(k, v) for k, v in enumerate(run, start=1)], color="ink", width=style.VECTOR)
        for k, v in enumerate(run, start=1):
            c.point((k, v), color="ink", r=1.3)
        c.caption = name
