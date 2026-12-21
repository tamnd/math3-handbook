"""C5, Chapter 5, fig:clf-opening. The 569 tumours of the WDBC data on the mean radius (across) and the mean concave
points (up), malignant filled and benign hollow. The dashed line is the rule of the opening section: among the
thresholds on one of the 10 raw mean measurements, either way round, the best on the 400 training tumours (split by
seed 20261111) is concave points > 0.04846, with 37 training errors. On the 169 test tumours it makes 13 errors, 10
benign tumours called malignant and 3 malignant tumours called benign. The program checks these numbers."""

import numpy as np

from _clf import confusion, errors, tumours, wdbc
from mhb.figlib import WIDE, figure

X, Y, NAMES = wdbc()
Xtr, ytr, Xte, yte, _ = tumours(scale=False)
assert len(Y) == 569 and Y.sum() == 212 and len(ytr) == 400 and ytr.sum() == 153 and yte.sum() == 59
best = (401, None, None, None)
for j in range(10):
    v = Xtr[:, j]
    for sign in (1, -1):
        e = ((sign * (v[None, :] - v[:, None]) > 0).astype(int) != ytr[None, :]).sum(1)
        i = int(np.argmin(e))
        if e[i] < best[0]:
            best = (int(e[i]), j, v[i], sign)
E, J, CUT, SIGN = best
assert (E, NAMES[J], SIGN, round(CUT, 5)) == (37, "concave_points_mean", 1, 0.04846)
PRED = (Xte[:, J] > CUT).astype(int)
CM = confusion(PRED, yte, 2)
assert errors(PRED, yte) == 13 and CM[0, 1] == 10 and CM[1, 0] == 3
R, CP = X[:, NAMES.index("radius_mean")], X[:, J]
assert 6.9 < R.min() and R.max() < 28.2 and CP.min() >= 0 and CP.max() < 0.205

ALT = ("A scatter plot of 569 tumours, mean radius from 7 to 28 across and mean concave points from 0 to 0.2 up. "
       "The hollow benign dots crowd the lower left. The filled malignant dots spread to the upper right. A dashed "
       "horizontal line at 0.04846 separates most of them; a few dots of each kind lie on the wrong side.")


@figure("c5-clf-opening", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def opening(c):
    # The concave points are drawn times 100, so that the two axes take the same overhang.
    c.axes(5, 29, 0, 21, xlabel="", ylabel="", xticks=[5, 10, 15, 20, 25], yticks=[0, 5, 10, 15, 20],
           yticklabels=["0", "0.05", "0.1", "0.15", "0.2"], origin=(5, 0), zero="", over=0.6)
    c.text((29.6, 0), "mean radius", pos="below left", size="footnotesize")
    c.text((5, 22.5), "mean concave points", pos="right", size="footnotesize")
    for r, p, y in zip(R, CP, Y):
        if y == 0:
            c.point((r, 100 * p), color="series2", hollow=True, r=1.0)
    for r, p, y in zip(R, CP, Y):
        if y == 1:
            c.point((r, 100 * p), color="series1", r=0.9)
    c.path([(5, 100 * CUT), (29, 100 * CUT)], color="ink", width=0.7, dash="dashed")
    c.text((29, 100 * CUT), "0.04846", pos="above left", size="footnotesize", halo=True)
    c.text((7.5, 8), "benign", color="series2", size="footnotesize", halo=True)
    c.text((21, 18), "malignant", color="series1", size="footnotesize", halo=True)
