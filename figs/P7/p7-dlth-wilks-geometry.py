"""P7, Chapter 6, fig:dlth-wilks-geometry. The quadratic log-likelihood with the information matrix ((1.2, 0.6), (0.6, 0.9)), its
highest point (1.2, 2) and the line of the hypothesis through 0 with the direction (1, 0.35). The program computes the
point of the line with the largest value, and compares the drop with the squared distance in the coordinates I^(1/2) h.
"""

import numpy as np

from mhb.figlib import FULL, figure

INFO = np.array([[1.2, 0.6], [0.6, 0.9]])
VALUES, BASIS = np.linalg.eigh(INFO)
ROOT = BASIS @ np.diag(np.sqrt(VALUES)) @ BASIS.T
BACK = np.linalg.inv(ROOT)
assert np.allclose(ROOT @ ROOT, INFO)

TOP = np.array([1.2, 2.0])
LINE = np.array([1.0, 0.35])
FOOT = LINE * float(LINE @ INFO @ TOP) / float(LINE @ INFO @ LINE)
Z, FOOT_W, LINE_W = ROOT @ TOP, ROOT @ FOOT, ROOT @ LINE
R = float(np.linalg.norm(Z - FOOT_W))
assert abs((TOP - FOOT) @ INFO @ (TOP - FOOT) - R * R) < 1e-12
assert abs((Z - FOOT_W) @ LINE_W) < 1e-12 and abs(LINE @ INFO @ (TOP - FOOT)) < 1e-12

TURN = np.linspace(0, 2 * np.pi, 121)
CIRCLE = np.stack([np.cos(TURN), np.sin(TURN)], axis=1)
ALT = ("(a) Two ellipses around a point above. The larger one touches a line through 0 at a second point. (b) Two "
       "circles around a point, and a line through 0 that touches the larger one. A dashed segment joins the center and the point of contact at a "
       "right angle.")


def scene(c, top, foot, line, back, names):
    c.axes(-0.5, 3.2, -0.5, 3.4, xlabel=names[0], ylabel=names[1], xticks=[], yticks=[], over=0.15, zero="")
    for radius in (0.6 * R, R):
        c.curve([tuple(top + radius * (back @ u)) for u in CIRCLE], width=1.0)
    ends = [t for t in (-0.5, 3.2 / float(np.max(line)))]
    c.segment(tuple(ends[0] * line), tuple(ends[1] * line), color="ink", width=1.0)
    c.point(tuple(top), names[2], pos="above", r=1.6, gap=2)
    c.point(tuple(foot), names[3], pos="below right", r=1.6)
    c.point((0, 0), "0", pos="below right", r=1.6, size="footnotesize")


@figure("p7-dlth-wilks-geometry", size=(FULL, 2.6), panels=2, share=False, aspect="equal", alt=ALT)
def geometry(a, b):
    scene(a, TOP, FOOT, LINE, BACK, ("h_1", "h_2", "\\hat h", "\\hat h^0"))
    a.caption = "the coordinates $h$"
    scene(b, Z, FOOT_W, LINE_W, np.eye(2), ("w_1", "w_2", "Z_n", "\\Pi Z_n"))
    b.segment(tuple(Z), tuple(FOOT_W), color="ink", width=0.9, dash="dashed")
    b.right_angle(tuple(FOOT_W), tuple(Z), tuple(FOOT_W - LINE_W))
    b.caption = "the coordinates $w$"
