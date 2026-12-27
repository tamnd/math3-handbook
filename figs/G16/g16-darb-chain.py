"""G16, Chapter 2, fig:darb-chain. A chain of Darboux charts that moves a point x to a point y.

Four discs stand for the balls of Darboux charts. The program asserts that each segment lies in its disc, that the
center of a disc is the first point of its segment, and that the point y_1 lies outside all discs.
"""

import math

import numpy as np

from mhb.figlib import figure, style

P = np.array([(0.0, 0.0), (1.05, 0.5), (2.2, 0.2), (3.15, 0.85), (4.2, 0.55)])
R = np.array([1.35, 1.4, 1.35, 1.35]) * 0.98
Y1 = (2.1, 1.9)
s = np.linspace(0, 1, 51)[:, None]
t = np.linspace(0, 2 * math.pi, 241)
M = np.array([2.0 + 4.0 * np.sign(np.cos(t)) * abs(np.cos(t)) ** 0.7,
              0.4 + 2.05 * np.sign(np.sin(t)) * abs(np.sin(t)) ** 0.7]).T
for j in range(4):
    assert np.max(np.linalg.norm(s * (P[j + 1] - P[j]), axis=1)) < R[j] - 0.1
    assert math.dist(Y1, P[j]) > R[j] + 0.05
    assert np.min(np.linalg.norm(M - P[j], axis=1)) > R[j] + 0.05

ALT = ("Four overlapping shaded discs inside a large region with a smooth boundary. Four arrows lead from a point x "
       "at the left through three points to a point y at the right. Each arrow starts at the center of a disc and "
       "ends inside this disc. A point marked y with index 1 lies above the discs.")


@figure("g16-darb-chain", size=(5.0, 2.7), alt=ALT)
def chain(c):
    c.path(M, color="ink", width=style.VECTOR, closed=True)
    for j in range(4):
        c.region(P[j] + R[j] * np.array([np.cos(t), np.sin(t)]).T, color="series3", k=0.88)
    for j in range(4):
        c.circle(P[j], R[j], color="series3", width=0.7)
        c.arrow(P[j], P[j + 1], color="series2", width=1.3)
    for p, l, pos in zip(P, ("x", None, None, None, "y"), ("above", "auto", "auto", "auto", "below")):
        c.point(p, l, pos=pos)
    c.point(Y1, "y_1", pos="left")
    c.label((5.3, -0.9), "M", pos="center")
