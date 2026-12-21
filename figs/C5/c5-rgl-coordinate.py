"""C5, Chapter 4, fig:rgl-coordinate. The gap F(b_k) - F* of the lasso objective of the wines after k sweeps of
cyclic coordinate descent from 0, for lam = 0.03 and lam = 0.003, and after k steps of the proximal gradient method
of C4 with the step 1/L for lam = 0.003, on a logarithmic scale. A sweep and a step cost about the same. F* is the
value after coordinate descent to the tolerance 1e-15. Gaps below 1e-13 are not drawn."""

import numpy as np

from _rgl import Wines, soft
from mhb.figlib import FULL, figure

W = Wines()
L = np.linalg.eigvalsh(W.G).max()
GAPS = {}
for lam in (0.03, 0.003):
    best, sweeps = W.cd(np.zeros(11), lam, tol=1e-15)
    fs = W.objective(best, lam)
    h = [W.objective(np.zeros(11), lam) - fs]
    W.cd(np.zeros(11), lam, tol=0, sweeps=40, trace=lambda b: h.append(W.objective(b, lam) - fs))
    GAPS[("cd", lam)] = np.array(h)
b, h = np.zeros(11), [W.objective(np.zeros(11), 0.003) - fs]
for _ in range(40):
    b = soft(b - (W.G @ b - W.g) / L, 0.003 / L)
    h.append(W.objective(b, 0.003) - fs)
GAPS[("ista", 0.003)] = np.array(h)
A, B, I = GAPS[("cd", 0.03)], GAPS[("cd", 0.003)], GAPS[("ista", 0.003)]
assert round(L, 2) == 3.09 and A[14] < 1e-11 and B[20] > 1e-6 and B[40] < 1e-11
assert I[40] > 1e-4 and np.all(np.diff(I) <= 0) and np.all(np.diff(A[A > 1e-13]) < 0)

ALT = ("Three curves of the gap in the lasso objective of the wines, on a logarithmic scale from 1 down to 10^-13, "
       "against the sweep from 0 to 40. Coordinate descent with lam = 0.03 falls fastest and is below 10^-13 within "
       "about 16 sweeps. With lam = 0.003 it falls more slowly and passes 10^-11 within 40 sweeps. The proximal "
       "gradient method with lam = 0.003 stays above 10^-4 after 40 steps.")


def show(c, gaps, col, dash):
    pts = [(k, np.log10(g)) for k, g in enumerate(gaps) if g > 1e-13]
    c.path(pts, color=col, width=1.0, dash=dash)


@figure("c5-rgl-coordinate", size=(FULL, 2.4), aspect="auto", alt=ALT)
def coordinate(c):
    c.axes(0, 40, -13, 0, xlabel="k", ylabel="", xticks=[0, 10, 20, 30, 40], yticks=[-12, -9, -6, -3, 0],
           yticklabels=["10^{-12}", "10^{-9}", "10^{-6}", "10^{-3}", "1"], origin=(0, -13), zero="", over=0.5)
    show(c, A, "series1", "solid")
    show(c, B, "series2", "dashed")
    show(c, I, "series3", "dotted")
    k = max(k for k, g in enumerate(A) if g > 1e-13)
    c.label((k, np.log10(A[k])), r"\lambda = 0.03", pos="right", size="footnotesize", color="series1")
    c.label((30, np.log10(B[30])), r"\lambda = 0.003", pos="above right", size="footnotesize", color="series2")
    c.text((40, np.log10(I[40])), "proximal gradient", pos="below left", size="footnotesize", color="series3")
