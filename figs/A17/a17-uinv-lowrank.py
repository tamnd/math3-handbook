"""A17, Chapter 5, fig:uinv-lowrank. The distance from A = diag(3, 1) to B_t = diag(t, 0) for t in [0, 6], in the
operator norm, the Frobenius norm and the trace norm.

The method: at each of 601 values of t the program computes the singular values of A - B_t with numpy, and from
them the three norms. It checks them against the formulas max(|3 - t|, 1), sqrt((3 - t)^2 + 1) and |3 - t| + 1 of
the text, that all three have the smallest value 1 at t = 3, that the operator norm is 1 exactly for 2 <= t <= 4,
and that the other two are 1 only at t = 3.
"""

import numpy as np

from mhb.figlib import FULL, figure

A = np.diag([3.0, 1.0])
TS = np.linspace(0, 6, 601)


def norms(t):
    s = np.linalg.svd(A - np.diag([t, 0.0]), compute_uv=False)
    return s[0], np.sqrt(np.sum(s ** 2)), np.sum(s)


VALS = np.array([norms(t) for t in TS])
assert np.allclose(VALS[:, 0], np.maximum(np.abs(3 - TS), 1))
assert np.allclose(VALS[:, 1], np.sqrt((3 - TS) ** 2 + 1))
assert np.allclose(VALS[:, 2], np.abs(3 - TS) + 1)
assert np.all(VALS >= 1 - 1e-12) and np.allclose(norms(3.0), 1)
FLAT = np.isclose(VALS[:, 0], 1)
assert np.allclose(TS[FLAT][[0, -1]], [2, 4])
assert np.all(np.isclose(TS[np.isclose(VALS[:, 1], 1)], 3)) and np.all(np.isclose(TS[np.isclose(VALS[:, 2], 1)], 3))
# The labels stand to the right of t = 6, where the values are 3, sqrt 10 and 4; they are spread apart there.
END = VALS[-1]
assert np.allclose(END, [3, np.sqrt(10), 4])
LABY = [2.75, 3.4, 4.0]

ALT = ("A graph with t from 0 to 6 on the horizontal axis and the distance on the vertical axis. Three V-shaped "
       "curves have their lowest point 1 at t = 3, marked by a black dot. The trace norm curve is a V with straight "
       "sides from 4 down to 1 and back to 4. The Frobenius curve is a smooth valley from 3.16 to 1 and back. The "
       "operator norm curve is flat at height 1 from t = 2 to t = 4 and rises to 3 at both ends.")

NAMES = [r"\lVert A - B_t \rVert", r"\lVert A - B_t \rVert_F", r"\lVert A - B_t \rVert_1"]
STYLE = [("series1", "solid"), ("series2", "dashed"), ("series3", "dotted")]


@figure("a17-uinv-lowrank", size=(FULL, 2.6), aspect="auto", alt=ALT)
def lowrank(cv):
    cv.axes(0, 6, 0, 4.3, xlabel="t", ylabel="", xticks=[1, 2, 3, 4, 5, 6], yticks=[1, 2, 3, 4], over=0.25)
    for i in range(3):
        color, dash = STYLE[i]
        cv.curve(np.c_[TS, VALS[:, i]], color=color, dash=dash)
        cv.segment((6.0, END[i]), (6.25, LABY[i]), color="muted", width=0.4)
        cv.label((6.25, LABY[i]), NAMES[i], pos="right", color=color, size="footnotesize")
    cv.point((3, 1), color="ink", r=2.2)
