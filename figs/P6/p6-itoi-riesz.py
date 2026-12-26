"""P6, Chapter 2, fig:itoi-riesz. The integral as the vector that represents a functional on H^2.

A schematic plane for H^2. The level sets of Phi(N) = <X, N> are the lines perpendicular to X = H . M. The program
checks that the dots H^n . M approach X and that each level line meets the arrow at the right angle.
"""

import numpy as np
from mhb.figlib import figure

X = np.array([2.4, 1.2])
U = X / np.linalg.norm(X)
V = np.array([-U[1], U[0]])
LEVELS = [0.8, 1.6, float(np.linalg.norm(X)), 3.4]
NEAR = [X + 0.62 ** n * np.array([0.9, -1.0]) for n in range(1, 6)]

assert abs(LEVELS[2] - 2.6833) < 1e-4 and LEVELS[1] < LEVELS[2] < LEVELS[3]
assert all(np.linalg.norm(NEAR[i + 1] - X) < np.linalg.norm(NEAR[i] - X) for i in range(4))
assert abs(float((LEVELS[2] * U) @ U) - LEVELS[2]) < 1e-12 and abs(float(U @ V)) < 1e-12

ALT = ("A plane with four parallel slanted lines. An arrow from the point 0 ends on the third line and is "
       "perpendicular to all of them; its tip is labelled H dot M. Five dots come in toward the tip from below "
       "right, and the first one is labelled H to the n dot M. One line carries the label Phi of N equals c.")


def seg(c, half=1.7):
    p = c * U
    return [tuple(np.round(p - half * V, 4)), tuple(np.round(p + half * V, 4))]


@figure("p6-itoi-riesz", size=(3.2, 2.3), alt=ALT)
def riesz(c):
    for lv in LEVELS:
        c.path(seg(lv), color="muted", width=0.5)
    c.arrow((0, 0), tuple(X), color="series1", width=1.1)
    c.point((0, 0), "0", pos="below left")
    c.label(tuple(X), r"H \cdot M", pos="above left", color="series1")
    for i, p in enumerate(NEAR):
        c.point(tuple(np.round(p, 4)), color="series2", r=1.4)
    c.label(tuple(np.round(NEAR[0], 4)), r"H^n \cdot M", pos="right", color="series2")
    end = seg(LEVELS[3])[1]
    c.label(end, r"\Phi(N) = c", pos="right", color="muted", size="footnotesize")
