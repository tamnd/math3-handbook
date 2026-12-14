"""A1, Chapter 10, fig:orthogonal-maps. A rotation and a reflection: the two kinds of 2 by 2 orthogonal matrix.

The method: the shape is a flag, a pole with a flag on one side, so that a reflection shows. The left panel turns it
by Q = [[cos t, -sin t], [sin t, cos t]] with t = 60 degrees (det Q = 1); the right panel reflects it by
Q = [[cos 2s, sin 2s], [sin 2s, -cos 2s]] across the line at s = 30 degrees (det Q = -1). The program checks
Q^T Q = I and the determinant for each, and that every side of the flag keeps its length.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

FLAG = np.array([[0.0, 0.0], [0.0, 2.0], [1.2, 1.6], [0.0, 1.2]]).T * 1.0 + np.array([[0.6], [0.2]])
T, S = math.radians(60), math.radians(30)
ROT = np.array([[math.cos(T), -math.sin(T)], [math.sin(T), math.cos(T)]])
REF = np.array([[math.cos(2 * S), math.sin(2 * S)], [math.sin(2 * S), -math.cos(2 * S)]])
for Q, d in ((ROT, 1), (REF, -1)):
    assert np.allclose(Q.T @ Q, np.eye(2)) and abs(np.linalg.det(Q) - d) < 1e-12
    for i in range(4):
        side = FLAG[:, (i + 1) % 4] - FLAG[:, i]
        assert abs(np.linalg.norm(Q @ side) - np.linalg.norm(side)) < 1e-12
ALT = ("Two panels with a small flag near the origin. On the left the flag is turned by 60 degrees about the origin "
       "and still points the same way round. On the right it is reflected across a dashed line at 30 degrees, and "
       "the reflected flag points the other way round.")


def draw_flag(c, pts, color, k):
    pole = [pts[:, 0], pts[:, 1]]
    c.region([pts[:, 1], pts[:, 2], pts[:, 3]], color=color, k=k, edge=color)
    c.segment(*pole, color=color, width=1.0)


def panel(c, Q, words):
    c.axes(-2.6, 2.4, -0.6, 2.6, xlabel="", ylabel="", xticks=(), yticks=(), zero="")
    draw_flag(c, FLAG, "muted", 0.85)
    draw_flag(c, Q @ FLAG, "accent", 0.75)
    c.text((-0.1, -0.95), words, size="footnotesize")


@figure("a1-orthogonal-maps", size=(FULL, 2.2), panels=2, alt=ALT)
def orthogonal_maps(a, b):
    panel(a, ROT, r"rotation, $\det Q = 1$")
    a.arc((0, 0), 1.0, math.degrees(math.atan2(0.2, 0.6)), math.degrees(math.atan2(0.2, 0.6)) + 60, color="ink",
          width=0.5, arrow="->")
    m = np.array([math.cos(S), math.sin(S)])
    b.segment(-0.6 * m, 2.9 * m, color="ink", dash="dashed", width=0.4)
    panel(b, REF, r"reflection, $\det Q = -1$")
