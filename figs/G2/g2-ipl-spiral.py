"""G2, Chapter 2, fig:ipl-spiral. A spiral similarity.

f(x) = c + 0.8 R_30 (x - c) with centre c = (0, 0). The triangle T near the angle 0 and four of its images turn about
c and shrink. The point x at the angle 180 degrees and five of its images lie on the logarithmic spiral
r = |x| 0.8^(phi / 30), drawn muted. The program checks that each drawn image is f of the one before and that the
spiral passes through the points.
"""

import math

import numpy as np

from mhb.figlib import figure

k, th = 0.8, math.radians(30)
A = k * np.array([[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]])
f = lambda X: X @ A.T

T = [np.array([[1.75, -0.25], [2.35, -0.05], [1.85, 0.35]])]
for _ in range(4):
    T.append(f(T[-1]))
X = [np.array([-2.3, 0.0])]
for _ in range(5):
    X.append(f(X[-1]))
r0 = 2.3
phis = np.linspace(math.pi, math.pi + 9 * math.pi, 900)
SP = np.array([[r0 * k ** ((p - math.pi) / th) * math.cos(p), r0 * k ** ((p - math.pi) / th) * math.sin(p)] for p in phis])
for j, x in enumerate(X):
    p = math.pi + j * th
    assert np.allclose(x, [r0 * k ** j * math.cos(p), r0 * k ** j * math.sin(p)])
for U, V in zip(T, T[1:]):
    assert np.allclose(f(U), V)

ALT = ("A centre c. A coloured triangle T to the right of c and four grey copies, each turned 30 degrees "
       "counterclockwise about c and shrunk by 0.8. To the left of c a point x and its images f(x), f squared of x "
       "and so on, on a grey spiral that winds in to c.")


@figure("g2-ipl-spiral", size=(3.2, 1.95), alt=ALT)
def spiral(c):
    c.view(-2.75, 2.75, -1.75, 1.55)
    c.path(SP, color="muted", width=0.5)
    for i, V in enumerate(T):
        if i == 0:
            c.region(V, color="accent")
            c.polygon(V, color="accent")
        else:
            c.polygon(V, color="muted")
    c.label(T[0][1], "T", pos="right", color="accent")
    c.label(T[1].mean(axis=0) + np.array([0.18, 0.12]), "f(T)", pos="above right")
    for j, x in enumerate(X):
        c.point(x)
    c.label(X[0], "x", pos="left")
    c.label(X[1], "f(x)", pos="below left")
    c.label(X[2], r"f^2(x)", pos="below")
    c.point((0, 0))
    c.label((-0.3, 0), "c", pos="left")
