"""P2, Chapter 10, fig:ols-overfit (08-ols-model-choice.md). Training error and cross-validation by degree.

Simulated, seed 36: n = 15 points with x uniform on [-1, 1] and y = sin(pi x) + 0.3 z. Panel (a) shows the data and
the least squares polynomials of degree 1, 3 and 9. Panel (b) shows, for degree 0 to 9, the training error RSS/n,
which never rises, and the leave-one-out error CV of def:ols-loocv, computed with the shortcut of
thm:ols-loocv-shortcut and checked here against n refits. CV has its minimum 0.045 at degree 3.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

RNG = np.random.default_rng(36)
N = 15
X = RNG.uniform(-1, 1, N)
Y = np.sin(np.pi * X) + 0.3 * RNG.standard_normal(N)
DEG = range(10)
TRAIN, CV, COEF = [], [], {}
for d in DEG:
    V = np.vander(X, d + 1, increasing=True)
    b = np.linalg.lstsq(V, Y, rcond=None)[0]
    e = Y - V @ b
    h = np.diag(V @ np.linalg.pinv(V))
    cv = np.mean((e / (1 - h)) ** 2)
    brute = np.mean([(Y[i] - np.vander(X[i:i + 1], d + 1, increasing=True)
                      @ np.linalg.lstsq(np.delete(V, i, 0), np.delete(Y, i), rcond=None)[0])[0] ** 2 for i in range(N)])
    assert abs(cv - brute) < 1e-6 * max(1, brute), (d, cv, brute)
    TRAIN.append(e @ e / N)
    CV.append(cv)
    COEF[d] = b
assert int(np.argmin(CV)) == 3 and abs(CV[3] - 0.045) < 1e-3
assert all(TRAIN[d + 1] <= TRAIN[d] + 1e-12 for d in range(9))
assert abs(CV[9] - 0.867) < 1e-3
LO, HI = X.min(), X.max()

ALT = ("Two panels. (a) Fifteen points that follow a sine shape on the interval from -0.7 to 0.9, with a straight "
       "line that misses the bends, a cubic that follows them, and a degree 9 curve that bends to pass close to each "
       "point. (b) Against the degree 0 to 9, the training error falls all the way, while the cross-validation error "
       "falls to its lowest value 0.045 at degree 3 and then rises, with a drop at degree 8, to 0.87 at degree 9.")


@figure("p2-ols-overfit", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def overfit(a, b):
    a.axes(-1, 1, -2, 2.5, xlabel="x", ylabel="y", xticks=[-1, -0.5, 0, 0.5, 1], yticks=[-2, -1, 0, 1, 2],
           origin=(-1, -2), zero="", over=0.4)
    for d, col, w in ((1, "series1", style.CONSTR), (3, "series2", style.CURVE), (9, "series3", style.CONSTR)):
        a.function(lambda t, c=COEF[d]: float(np.polyval(c[::-1], t)), LO, HI, color=col, width=w)
    for u, v in zip(X, Y):
        a.point((u, v), color="ink", r=1.3)
    a.label((-0.6, -1.6), r"\text{degree 9}", pos="right", size="scriptsize", color="series3")
    b.axes(-0.5, 9.5, 0, 0.95, xlabel=r"\text{degree}", ylabel=r"\text{error}", xticks=list(range(0, 10)),
           yticks=[0.2, 0.4, 0.6, 0.8], origin=(-0.5, 0), zero="", over=0.4)
    b.curve(list(zip(DEG, TRAIN)), color="series1", width=style.CURVE)
    b.curve(list(zip(DEG, CV)), color="series2", width=style.CURVE)
    for d in DEG:
        b.point((d, TRAIN[d]), color="series1", r=1.4)
        b.point((d, CV[d]), color="series2", r=1.4)
    b.label((6, 0.55), r"\text{CV}", pos="above", size="scriptsize", color="series2")
    b.label((7, 0.04), r"\text{RSS}/n", pos="above", size="scriptsize", color="series1")
    a.caption = "degrees 1, 3 and 9"
    b.caption = "training error and CV"
