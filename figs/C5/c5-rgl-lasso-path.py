"""C5, Chapter 4, fig:rgl-lasso-path. The lasso path of the 1199 standardized training wines, from lam_max = 0.394
down to lam_max / 1000. The coefficients come from the knots of least angle regression with the lasso modification,
joined by straight lines in lam; the horizontal axis is lam on a logarithmic scale, falling to the right. The
program checks the knots against coordinate descent, and the order of entry and the knots of the text."""

import numpy as np

from _rgl import Wines, grid, lars
from mhb.figlib import FULL, figure

W = Wines()
K = lars(W.G, W.g)
KL = np.array([k[0] for k in K])
KB = np.array([k[1] for k in K])
ix = {s: i for i, s in enumerate(W.names)}
EVENTS = [(W.names[v] if v is not None else None, e) for _, _, v, e in K]
assert [n for n, e in EVENTS[:7]] == ["alcohol", "volatile acidity", "sulphates", "total sulfur dioxide",
                                       "chlorides", "fixed acidity", "pH"] and all(e for _, e in EVENTS[:7])
assert EVENTS[7] == ("fixed acidity", False) and EVENTS[11] == ("fixed acidity", True)
assert [n for n, _ in EVENTS[8:13]] == ["free sulfur dioxide", "citric acid", "residual sugar", "fixed acidity",
                                        "density"] and len(K) == 14
assert [round(v, 4) for v in KL[:8]] == [0.394, 0.298, 0.1492, 0.0745, 0.0717, 0.0624, 0.0571, 0.0418]
assert [round(v, 5) for v in KL[8:13]] == [0.01435, 0.0113, 0.00859, 0.00675, 0.00148]
assert np.abs(KB[-1] - W.ls).max() < 1e-12
b = np.zeros(11)
for lam, bk, _, _ in K[:-1]:  # coordinate descent from the last knot reaches the next knot
    b, _ = W.cd(b, lam, tol=1e-14)
    assert np.abs(b - bk).max() < 1e-8


def coef(lam):
    """The coefficients at lam, linear in lam between the knots."""
    k = np.searchsorted(-KL, -lam)
    if k == 0:
        return KB[0]
    t = (KL[k - 1] - lam) / (KL[k - 1] - KL[k])
    return (1 - t) * KB[k - 1] + t * KB[k]


GRID = grid(W.lam_max, 1e-3, 400)
PATH = np.array([coef(l) for l in GRID])
BEST = grid(W.lam_max, 1e-3, 100)[37]
X = -np.log10(GRID)
SHOW = [("alcohol", "series1"), ("volatile acidity", "series2"), ("sulphates", "series3"),
        ("density", "series4"), ("fixed acidity", "series5")]

ALT = ("Eleven lasso coefficients of the wines against the weight, which falls from 0.394 on the left to 0.0004 on "
       "the right on a logarithmic scale. All coefficients are 0 at the left. Alcohol leaves 0 first and rises to "
       "0.32, volatile acidity enters second and falls to -0.20, sulphates enter third and rise to 0.17. Fixed "
       "acidity enters, returns to 0 and enters again; density enters last. A dashed line marks lam = 0.030.")


@figure("c5-rgl-lasso-path", size=(FULL, 2.6), aspect="auto", alt=ALT)
def lasso_path(c):
    x0, x1 = X[0], X[-1]
    c.axes(x0, x1, -0.22, 0.34, xlabel=r"\lambda", ylabel="", xticks=[1, 2, 3],
           xticklabels=["10^{-1}", "10^{-2}", "10^{-3}"], yticks=[-0.2, -0.1, 0.1, 0.2, 0.3], origin=(x0, 0),
           zero="", over=0.12)
    c.path([(-np.log10(BEST), -0.22), (-np.log10(BEST), 0.34)], color="muted", width=0.5, dash="dashed")
    colour = dict(SHOW)
    for j, name in enumerate(W.names):
        if name not in colour:
            c.path(list(zip(X, PATH[:, j])), color="muted", width=0.6)
    for name, col in SHOW:
        c.path(list(zip(X, PATH[:, ix[name]])), color=col, width=1.0)
    for name, col in SHOW:
        j = ix[name]
        if name in ("density", "fixed acidity"):
            continue
        c.text((x1, PATH[-1, j]), name, pos="left", size="footnotesize", color=col, halo=True)
    fa, de = ix["fixed acidity"], ix["density"]
    k = int(np.argmax(PATH[:, fa] * (X < 1.4)))
    c.text((X[k], PATH[k, fa]), "fixed acidity", pos="above", size="footnotesize", color="series5")
    c.text((x1, PATH[-1, de]), "density", pos="below left", size="footnotesize", color="series4")
