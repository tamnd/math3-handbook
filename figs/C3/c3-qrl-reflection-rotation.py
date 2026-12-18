"""C3, Chapter 4, fig:qrl-reflection-rotation. A letter F under the reflection H = [[0.6, 0.8], [0.8, -0.6]]
and under the rotation G = [[0.6, 0.8], [-0.8, 0.6]].

The program checks that both maps send (3, 4) to (5, 0), that det H = -1 and det G = 1, and that the mirror of H,
the line of the eigenvector for the eigenvalue 1, has the direction (2, 1). It checks the orientation of the letter
by the signed area of its outline: positive for the letter and for its image under G, negative under H."""

import numpy as np

from mhb.figlib import FULL, figure

H = np.array([[0.6, 0.8], [0.8, -0.6]])
G = np.array([[0.6, 0.8], [-0.8, 0.6]])
P = np.array([3.0, 4.0])
assert np.allclose(H @ P, (5, 0)) and np.allclose(G @ P, (5, 0))
assert abs(np.linalg.det(H) + 1) < 1e-15 and abs(np.linalg.det(G) - 1) < 1e-15
assert np.allclose(H @ np.array([2.0, 1.0]), (2, 1))

F = np.array([(0, 0), (0.45, 0), (0.45, 0.95), (1.15, 0.95), (1.15, 1.35), (0.45, 1.35), (0.45, 1.85),
              (1.45, 1.85), (1.45, 2.25), (0, 2.25)]) + np.array([1.6, 1.8])


def area(pts):
    x, y = pts[:, 0], pts[:, 1]
    return 0.5 * float(np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y))


assert area(F) > 0 and area(F @ G.T) > 0 and area(F @ H.T) < 0

ALT = ("Two panels with the same axes. In each, a grey letter F stands upright with its lower left corner near "
       "(1.6, 1.8), and a black dot marks (3, 4). (a) A dashed line through the origin with slope one half is the "
       "mirror; the accent image of the F lies below it, near the first axis, and reads backward. (b) The accent "
       "image of the F is the letter turned clockwise, and it reads forward. In both panels an accent dot marks "
       "(5, 0).")


@figure("c3-qrl-reflection-rotation", size=(FULL, 2.3), panels=2, alt=ALT)
def panels(a, b):
    for cv, M, cap in ((a, H, r"$\det = -1$"), (b, G, r"$\det = +1$")):
        cv.axes(-0.3, 5.6, -1.2, 4.6, xlabel="", ylabel="", xticks=(1, 2, 3, 4, 5), yticks=(-1, 1, 2, 3, 4),
                zero="")
        if M is H:
            cv.segment((-0.3, -0.15), (5.6, 2.8), color="muted", width=0.7, dash="dashed")
        cv.region([tuple(p) for p in F], color="muted", k=0.55, edge="muted", width=0.6)
        cv.region([tuple(p) for p in F @ M.T], color="accent", k=0.45, edge="accent", width=0.6)
        cv.point(tuple(P), r=1.7)
        cv.point((5, 0), r=1.7, color="accent")
        cv.caption = cap
