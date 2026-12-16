"""P2, Chapter 10, fig:ols-collinear (07-ols-ridge.md). The cost of correlated regressors.

Simulated, seed 7. Two fixed designs with n = 20 rows (1, x1, x2): in (a) x1 and x2 are drawn independent, in (b) the
second is 0.95 x1 + 0.31 z, so their sample correlation is 0.97. Each panel shows 200 fits (b1, b2) to
y = 1 + x1 + x2 + noise with sigma = 1, and the 95% ellipse of the exact covariance sigma^2 (X^T X)^{-1}
(thm:ols-moments). The program checks that the variances in (b) are about 1/(1 - r^2) times those in (a) and that
between 180 and 200 of the points lie inside each ellipse.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

RNG = np.random.default_rng(7)
N, REPS, CHI2 = 20, 200, 5.991465
PANELS = []
for rho in (0.0, 0.95):
    z = RNG.standard_normal((N, 2))
    x1 = z[:, 0]
    x2 = rho * x1 + np.sqrt(1 - rho**2) * z[:, 1] if rho else z[:, 1]
    X = np.column_stack([np.ones(N), x1, x2])
    C = np.linalg.inv(X.T @ X)[1:, 1:]
    B = np.array([np.linalg.lstsq(X, X @ np.ones(3) + RNG.standard_normal(N), rcond=None)[0][1:] for _ in range(REPS)])
    q = np.einsum("ij,jk,ik->i", B - 1, np.linalg.inv(C), B - 1)
    inside = int((q <= CHI2).sum())
    assert 180 <= inside <= 200, inside
    r = np.corrcoef(x1, x2)[0, 1]
    PANELS.append((B, C, r, inside))
R = PANELS[1][2]
assert 0.96 < R < 0.98 and abs(PANELS[0][2]) < 0.4
ratio = PANELS[1][1][0, 0] / PANELS[0][1][0, 0]
assert 5 < ratio < 25, ratio


def ellipse(C):
    w, V = np.linalg.eigh(C)
    t = np.linspace(0, 2 * np.pi, 200)
    pts = (V @ np.diag(np.sqrt(CHI2 * w)) @ np.vstack([np.cos(t), np.sin(t)])).T + 1
    return [tuple(p) for p in pts]


ALT = ("Two scatter plots of 200 estimated pairs b1, b2, each with an ellipse. (a) A small round cloud near the point "
       "(1, 1). (b) A long thin cloud along a falling diagonal through (1, 1), reaching from about -1 to 3 on each axis.")


@figure("p2-ols-collinear", size=(FULL, 2.4), panels=2, share=True, aspect="equal", alt=ALT)
def collinear(a, b):
    for p, (B, C, r, inside) in zip((a, b), PANELS):
        p.axes(-2, 4, -2, 4, xlabel=r"\hat\beta_1", ylabel=r"\hat\beta_2", xticks=[-1, 1, 3], yticks=[-1, 1, 3],
               origin=(-2, -2), zero="", over=0.5)
        for u, v in B:
            if -2 < u < 4 and -2 < v < 4:
                p.point((u, v), color="series1", r=0.8)
        p.curve(ellipse(C), color="series2", width=style.CURVE)
        p.point((1, 1), color="ink", r=1.6)
        p.caption = f"$r = {r:.2f}$"
