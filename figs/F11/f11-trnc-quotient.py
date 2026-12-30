"""F11, Chapter 7, fig:trnc-quotient. The set quotient of Fin(6) by the relation R(a, b) := (m(a) = m(b)), m = mod 3.

The left part has the six points of Fin(6) in three rows, the row of j holding j and j + 3. A line joins a and b when
R(a, b) has an element and a differs from b, and a rounded box holds each class. An arrow goes from each box to the
point [j] of Fin(6)/R on the right. The program computes the lines and the classes from m, checks that the classes
are the rows, that every line stays in its box, and that every label keeps clear of every line.
"""

import numpy as np

from f11trnc import clear, spot
from mhb.figlib import figure

W, H = 3.6, 2.0
YS = [1.45, 0.95, 0.45]
XP = [0.5, 1.2]
XQ = 3.0


def m(k):
    return k % 3


POS = {k: np.array([XP[k // 3], YS[k % 3]]) for k in range(6)}
EDGES = [(a, b) for a in range(6) for b in range(a + 1, 6) if m(a) == m(b)]
CLASSES = sorted({tuple(b for b in range(6) if m(b) == m(a)) for a in range(6)})
assert EDGES == [(0, 3), (1, 4), (2, 5)] and CLASSES == [(0, 3), (1, 4), (2, 5)]
BOXES = [(XP[0] - 0.18, y - 0.17, XP[1] + 0.18, y + 0.17) for y in YS]
for (a, b), bx in zip(EDGES, BOXES):
    for k in (a, b):
        assert bx[0] < POS[k][0] < bx[2] and bx[1] < POS[k][1] < bx[3]
ARROWS = [((BOXES[j][2] + 0.08, YS[j]), (XQ - 0.1, YS[j])) for j in range(3)]
LINES = [np.array([POS[a], POS[b]]) for a, b in EDGES]
LINES += [np.array([[x0, y0], [x1, y0], [x1, y1], [x0, y1], [x0, y0]]) for x0, y0, x1, y1 in BOXES]
LINES += [np.array(s) for s in ARROWS]
LABS = []
for k in range(6):
    LABS.append((spot(POS[k], "above", (0.035, 0.045), 0.04), (0.035, 0.045), str(k), "scriptsize"))
for j in range(3):
    LABS.append((spot((XQ, YS[j]), "right", (0.09, 0.055), 0.07), (0.09, 0.055), f"[{j}]", "scriptsize"))
LABS.append((np.array([(XP[0] + XP[1]) / 2, 1.83]), (0.25, 0.065), r"\mathrm{Fin}(6)", "footnotesize"))
LABS.append((np.array([XQ + 0.1, 1.83]), (0.33, 0.065), r"\mathrm{Fin}(6)/R", "footnotesize"))
for q, half, t, _ in LABS:
    assert clear(q, half, LINES, margin=0.015), t
    assert half[0] < q[0] < W - half[0] and half[1] < q[1] < H - half[1]
ALT = ("On the left, six dots in three rows: 0 and 3, 1 and 4, 2 and 5. A line joins the two dots of each row, and a "
       "rounded box holds each row. On the right, three dots labeled class of 0, class of 1 and class of 2, the set "
       "quotient Fin 6 by R. An arrow goes from each box to its class.")


@figure("f11-trnc-quotient", size=(W, H), alt=ALT)
def quotient(c):
    c.view(0, W, 0, H)
    for x0, y0, x1, y1 in BOXES:
        c.rounded_rect(x0, y0, x1, y1, 0.08, color="muted", width=0.6)
    for a, b in EDGES:
        c.segment(POS[a], POS[b], color="series1", width=0.9)
    for p, q in ARROWS:
        c.arrow(p, q, color="ink", width=0.6)
    for k in range(6):
        c.point(POS[k], r=2.0)
    for j in range(3):
        c.point((XQ, YS[j]), r=2.2, color="series1")
    for q, _, t, size in LABS:
        c.label(q, t, pos="center", size=size, math=True)
