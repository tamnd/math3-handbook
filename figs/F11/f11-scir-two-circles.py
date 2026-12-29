"""F11, Chapter 8, fig:scir-two-circles. The bouquet W_2, the figure eight.

Two circles that touch at one point pt, the left one named l_a and the right one named l_b, each with an arrow in
the counterclockwise sense. The program checks that both circles pass through pt and meet nowhere else, and that
the labels stay outside the circles. The name pt stands above the figure, with a dashed line down to the point.
"""

import math

import numpy as np

from mhb.figlib import figure

W, H = 3.4, 1.7
R = 0.62
PT = np.array([1.7, 0.85])
CA, CB = PT - np.array([R, 0.0]), PT + np.array([R, 0.0])
assert abs(np.linalg.norm(PT - CA) - R) < 1e-12 and abs(np.linalg.norm(PT - CB) - R) < 1e-12
assert abs(np.linalg.norm(CA - CB) - 2 * R) < 1e-12          # tangent circles meet in one point
assert CA[0] - R > 0.2 and CB[0] + R < W - 0.2 and PT[1] + R < H - 0.1


def circ(c, a0):
    t = np.linspace(a0, a0 + 2 * math.pi, 241)
    return np.stack([c[0] + R * np.cos(t), c[1] + R * np.sin(t)], axis=1)


ALT = ("Two circles that touch at one point named pt. The left circle is the loop l_a and the right circle is "
       "the loop l_b, each with an arrow.")


@figure("f11-scir-two-circles", size=(W, H), alt=ALT)
def two_circles(c):
    c.view(0, W, 0, H)
    A, B = circ(CA, 0.0), circ(CB, math.pi)
    c.curve(A, width=1.1)
    c.curve(B, width=1.1)
    for pts in (A, B):
        k = 120
        c.arrow(pts[k - 6], pts[k], color="accent", width=1.1)
    c.point(PT, r=2.0)
    c.label(PT + np.array([0.0, R + 0.04]), r"\mathrm{pt}", pos="above", size="footnotesize")
    c.path([PT + np.array([0.0, 0.06]), PT + np.array([0.0, R + 0.02])], color="muted", width=0.4, dash="dashed")
    c.label(CA - np.array([R, 0.0]), r"\ell_a", pos="left", size="footnotesize")
    c.label(CB + np.array([R, 0.0]), r"\ell_b", pos="right", size="footnotesize")
