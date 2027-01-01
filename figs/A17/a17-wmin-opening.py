"""A17, Chapter 2, fig:wmin-opening. The two eigenvalues of A + B as functions of the angle of B.

A = diag(2, 0) and B = uu^T with u = (cos t, sin t), the projection onto the line at the angle t. The two curves are
(3 + sqrt(5 + 4 cos 2t))/2 and (3 - sqrt(5 + 4 cos 2t))/2 on [0, pi]. The upper curve stays in the band [2, 3] and
the lower one in the band [0, 1], the two segments that the bounds of Weyl allow. The method: the program checks the
formula against numpy eigenvalues of A + B at 181 angles, and that the bands hold.
"""

import numpy as np

from mhb.figlib import FULL, figure, style, tint

A = np.diag([2.0, 0.0])
T = np.linspace(0.0, np.pi, 181)


def lam(t, sign):
    return (3 + sign * np.sqrt(5 + 4 * np.cos(2 * t))) / 2


for t in T:
    u = np.array([np.cos(t), np.sin(t)])
    ev = np.sort(np.linalg.eigvalsh(A + np.outer(u, u)))[::-1]
    assert np.allclose(ev, [lam(t, 1), lam(t, -1)])
    assert 2 - 1e-12 <= ev[0] <= 3 + 1e-12 and -1e-12 <= ev[1] <= 1 + 1e-12
assert np.isclose(lam(np.pi / 2, 1), 2) and np.isclose(lam(0, 1), 3)

ALT = ("A graph over the angle theta from 0 to pi. The upper curve starts at 3, falls to 2 at pi over 2 and rises "
       "back to 3 at pi. The lower curve starts at 0, rises to 1 at pi over 2 and falls back to 0. Two light bands, "
       "from 2 to 3 and from 0 to 1, hold the two curves.")

X = 1.6   # the length on the page of one unit of the angle


@figure("a17-wmin-opening", size=(FULL, 2.2), aspect="auto", alt=ALT)
def opening(cv):
    w = X * np.pi
    for lo, hi in ((2, 3), (0, 1)):
        cv.region([(0, lo), (w, lo), (w, hi), (0, hi)], color="accent", k=0.88)
    cv.axes(0, w, 0, 3.2, xlabel=r"\theta", ylabel="", xticks=[X * np.pi / 2, w],
            xticklabels=[r"\pi/2", r"\pi"], yticks=[1, 2, 3])
    cv.function(lambda x: lam(x / X, 1), 0, w, n=181, color="accent")
    cv.function(lambda x: lam(x / X, -1), 0, w, n=181, color="ink", width=style.VECTOR)
    cv.label((X * 0.2, 2.3), r"\lambda_1(A + B)", pos="right", size="footnotesize")
    cv.label((X * 0.2, 0.7), r"\lambda_2(A + B)", pos="right", size="footnotesize")
