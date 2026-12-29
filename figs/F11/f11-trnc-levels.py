"""F11, Chapter 7, fig:trnc-levels. The truncations of X = S^1 + S^2 at the levels 1, 0 and -1.

Four panels from left to right. The first shows X: a circle and a hollow ball, drawn as a sphere with its equator.
The second shows ||X||_1: the circle stays and the ball is filled. The third shows ||X||_0 with two points, one for each
part. The fourth shows ||X||_{-1} with one point. The program checks the number of parts in each panel, that every
shape stays in its panel, and that every label keeps clear of every line.
"""

import numpy as np

from f11trnc import clear, ellipse, spot
from mhb.figlib import figure, tint

W, H = 4.6, 1.5
PW = W / 4
Y = 0.9
R = 0.22
TITLES = [r"X", r"\lVert X \rVert_1", r"\lVert X \rVert_0", r"\lVert X \rVert_{-1}"]
PARTS = [2, 2, 2, 1]


def shapes(i):
    """The shapes of panel i: a list of (kind, center)."""
    x0 = PW * i
    if i < 2:
        return [("circle", np.array([x0 + 0.32, Y])), ("ball" if i == 0 else "disk", np.array([x0 + 0.83, Y]))]
    if i == 2:
        return [("point", np.array([x0 + 0.37, Y])), ("point", np.array([x0 + 0.78, Y]))]
    return [("point", np.array([x0 + PW / 2, Y]))]


LINES = []
for i in range(4):
    sh = shapes(i)
    assert len(sh) == PARTS[i]
    for kind, q in sh:
        if kind != "point":
            e = ellipse(q[0], q[1], R, R)
            assert np.all(e[:, 0] > PW * i + 0.05) and np.all(e[:, 0] < PW * (i + 1) - 0.05)
            LINES.append(e)
TOP = [np.array([PW * 0 + 0.32, Y]), np.array([PW * 0 + 0.83, Y])]
TITLE_AT = [np.array([PW * i + PW / 2, 0.3]) for i in range(4)]
for i in range(4):
    assert clear(TITLE_AT[i], (0.22, 0.06), LINES)
for q in TOP:
    assert clear(spot(q + (0, R), "above", (0.1, 0.05)), (0.1, 0.05), LINES)
ALT = ("Four panels. The first, X, shows a circle S one and a hollow ball S two drawn as a sphere with its equator. The "
       "second, the 1-truncation of X, shows the same circle with its hole and the ball filled in. The third, the "
       "0-truncation of X, shows two points. The fourth, the (-1)-truncation of X, shows one point.")


@figure("f11-trnc-levels", size=(W, H), alt=ALT)
def levels(c):
    c.view(0, W, 0, H)
    for i in range(1, 4):
        c.segment((PW * i, 0.12), (PW * i, H - 0.12), color="light", width=0.5)
    for i in range(4):
        for kind, q in shapes(i):
            if kind == "circle":
                c.circle(q, R, color="series1", width=1.0)
            elif kind == "ball":
                c.circle(q, R, color="series2", width=1.0)
                t = np.linspace(0, np.pi, 40)
                c.path(np.stack([q[0] + R * np.cos(t), q[1] - 0.07 * np.sin(t)], axis=1), color="series2", width=0.6)
                c.path(np.stack([q[0] + R * np.cos(t), q[1] + 0.07 * np.sin(t)], axis=1), color="series2", width=0.5,
                       dash="dashed")
            elif kind == "disk":
                c.circle(q, R, color="series2", width=1.0, fill=tint("series2", 0.6))
            else:
                c.point(q, r=2.2)
        c.label(TITLE_AT[i], TITLES[i], pos="center", size="footnotesize")
    c.label(TOP[0] + (0, R), r"S^1", pos="above", size="scriptsize", color="series1")
    c.label(TOP[1] + (0, R), r"S^2", pos="above", size="scriptsize", color="series2")
