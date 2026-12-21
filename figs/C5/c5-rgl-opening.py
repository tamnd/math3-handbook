"""C5, Chapter 4, fig:rgl-opening. Least squares on the 1199 training wines (the 400 test wines are drawn with the
seed 4), with the 11 measurements standardized. Each row is one measurement: the dot is its coefficient and the bar
runs two standard errors to each side. The rows are sorted by the coefficient. The program checks the coefficients,
the standard errors, the variance inflation factors and the test errors of the text."""

import numpy as np

from _rgl import Wines
from mhb.figlib import FULL, figure

W = Wines()
B = W.ls
R = W.y - W.Z @ B
S2 = R @ R / (W.n - 12)
SE = np.sqrt(S2 * np.diag(np.linalg.inv(W.Z.T @ W.Z)))
VIF = np.diag(np.linalg.inv(np.corrcoef(W.Z.T)))
C = np.corrcoef(W.Z.T)
ix = {s: i for i, s in enumerate(W.names)}
FA, VA, CA, DE, SU, AL = (ix[s] for s in ("fixed acidity", "volatile acidity", "citric acid", "density",
                                            "sulphates", "alcohol"))
assert len(W.train) == 1199 and list(W.test[:5] + 1) == [9, 18, 20, 22, 24]
assert [round(B[j], 3) for j in (AL, VA, SU, FA, DE, CA)] == [0.317, -0.196, 0.167, 0.026, -0.011, -0.053]
assert [round(SE[j], 3) for j in (AL, FA, DE, CA)] == [0.033, 0.052, 0.047, 0.033]
assert round(VIF[FA], 2) == 7.78 and round(VIF[DE], 2) == 6.24 and VIF.argsort()[-2:].tolist() == [DE, FA]
assert round(C[FA, DE], 3) == 0.663 and round(C[FA, CA], 3) == 0.675
assert round(np.sqrt(S2), 3) == 0.645 and round(W.ybar, 3) == 5.641
assert round(W.test_error(B), 3) == 0.436 and round(W.test_error(np.zeros(11)), 3) == 0.635
assert sum(abs(B) < 2 * SE) == 5
ORDER = np.argsort(B)

ALT = ("Eleven rows, one per measurement of the wines, sorted by the least squares coefficient, with a bar of two "
       "standard errors to each side. Alcohol is largest at 0.32 and sulphates follow at 0.17; volatile acidity is "
       "most negative at -0.20. The bars of fixed acidity and density are the widest, and they and three other rows "
       "cross zero.")


@figure("c5-rgl-opening", size=(FULL, 2.6), aspect="auto", alt=ALT)
def opening(c):
    c.axes(-0.47, 0.42, 0.3, 11.5, xlabel="b_j", ylabel="", xticks=[-0.2, -0.1, 0, 0.1, 0.2, 0.3, 0.4],
           yticks=[], origin=(-0.47, 0.3), zero="", over=0.03)
    c.path([(0, 0.4), (0, 11.4)], color="light", width=0.5)
    for row, j in enumerate(ORDER, start=1):
        c.path([(B[j] - 2 * SE[j], row), (B[j] + 2 * SE[j], row)], color="accent", width=0.9)
        c.point((B[j], row), color="accent", r=1.6)
        c.text((-0.46, row), W.names[j], pos="right", size="footnotesize")
