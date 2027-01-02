"""A17, Chapter 5, fig:uinv-nearest. The distance from A = [[2, 1], [0, 1]] to the rotation R(theta), in the operator
norm and in the Frobenius norm, for theta from -pi to pi.

The method: the program computes the polar factor U = W V^T from the singular value decomposition A = W S V^T, checks
that U is a rotation (det U = 1) by the angle arctan(-1/3), about -18.43 degrees, and that the singular values are
sqrt(3 + sqrt 5) and sqrt(3 - sqrt 5). At 721 angles it computes both distances with numpy and checks that they lie
between the values at U and at -U, as the theorem says, and that the grid minimum and maximum are near the angles of
U and -U.
"""

import numpy as np

from mhb.figlib import FULL, figure

A = np.array([[2.0, 1.0], [0.0, 1.0]])
W, S, VT = np.linalg.svd(A)
U = W @ VT
assert np.allclose(U.T @ U, np.eye(2)) and np.isclose(np.linalg.det(U), 1)
assert np.allclose(S, [np.sqrt(3 + np.sqrt(5)), np.sqrt(3 - np.sqrt(5))])
TU = np.degrees(np.arctan2(U[1, 0], U[0, 0]))
assert np.isclose(TU, np.degrees(np.arctan(-1 / 3)))


def rot(t):
    r = np.radians(t)
    return np.array([[np.cos(r), -np.sin(r)], [np.sin(r), np.cos(r)]])


def dists(t):
    d = A - rot(t)
    return np.linalg.norm(d, 2), np.linalg.norm(d, "fro")


TS = np.linspace(-180, 180, 721)
D = np.array([dists(t) for t in TS])
LO, HI = np.array(dists(TU)), np.array(dists(TU + 180))
assert np.allclose(LO, [S[0] - 1, np.sqrt((S[0] - 1) ** 2 + (1 - S[1]) ** 2)])
assert np.allclose(HI, [S[0] + 1, np.sqrt((S[0] + 1) ** 2 + (S[1] + 1) ** 2)])
assert np.all(D >= LO - 1e-12) and np.all(D <= HI + 1e-12)
for j in range(2):
    assert abs(TS[np.argmin(D[:, j])] - TU) <= 0.5
    assert abs(TS[np.argmax(D[:, j])] - (TU + 180)) <= 0.5
# The operator norm label sits below its curve at 90 degrees, under the Frobenius curve there. The Frobenius label
# sits above its curve at 45 degrees, well under the dashed line at the height ||A + U||.
AT = np.array(dists(90.0))
AF = dists(45.0)[1]
assert AT[1] - AT[0] > 0.3 and HI[0] - AF > 0.8

ALT = ("A graph with the angle theta from -pi to pi on the horizontal axis. Two wave-shaped curves have their "
       "lowest values, about 1.29, at theta = arctan(-1/3), about -0.32, marked by a vertical grey line, and "
       "their highest values half a turn later, at theta about 2.82. The Frobenius curve lies above the operator norm "
       "curve and reaches about 3.79; the operator norm curve reaches 3.29. Two dashed lines mark the heights "
       "1.29 and 3.29.")


@figure("a17-uinv-nearest", size=(FULL, 2.6), aspect="auto", alt=ALT)
def nearest(cv):
    # The horizontal axis is in radians, so that one overhang serves both axes.
    pi = np.pi
    cv.axes(-pi, pi, 0, 4.1, xlabel=r"\theta", ylabel="", xticks=[-pi, -pi / 2, pi / 2, pi],
            xticklabels=[r"-\pi", r"-\pi/2", r"\pi/2", r"\pi"], yticks=[1, 2, 3, 4], origin=(-pi, 0), zero="",
            over=0.25)
    tu = np.radians(TU)
    cv.segment((tu, 0), (tu, 4.0), color="muted", width=0.5)
    cv.label((tu, 4.0), r"\theta_U", pos="above", size="footnotesize")
    for h in (LO[0], HI[0]):
        cv.segment((-pi, h), (pi, h), color="muted", width=0.5, dash="dashed")
    cv.curve(np.c_[np.radians(TS), D[:, 0]], color="series1")
    cv.curve(np.c_[np.radians(TS), D[:, 1]], color="series2", dash="dashed")
    cv.label((pi / 2, AT[0]), r"\lVert A - R(\theta) \rVert", pos="below right", color="series1",
             size="footnotesize")
    cv.label((pi / 4, AF), r"\lVert A - R(\theta) \rVert_F", pos="above left", color="series2",
             size="footnotesize")
