"""C3, Chapter 7, fig:qra-subspace. Simultaneous iteration Q_{k+1} R_{k+1} = A Q_k with A = diag(3, 2, 0.5) in R^3,
from the orthonormal Q_0 of the columns (1, 0.4, 0.9) and (-0.5, 1, 1.2). The dominant invariant plane is
span(e_1, e_2). The program checks that the sine of the angle between span(Q_k) and that plane is 0.817, 0.329,
0.086 and 0.022 for k = 0 to 3, so that the ratio tends to lambda_3 / lambda_2 = 0.25, and that the first
column turns toward e_1 more slowly, at the rate lambda_2 / lambda_1 = 2/3."""

import math

import numpy as np

from mhb.figlib import WIDE, figure

A = np.diag([3.0, 2.0, 0.5])
Q = np.linalg.qr(np.array([[1, 0.4, 0.9], [-0.5, 1, 1.2]]).T)[0]
QS = []
for k in range(4):
    Q = Q * np.sign([Q[0, 0], Q[1, 1]])
    QS.append(Q.copy())
    Q = np.linalg.qr(A @ Q)[0]
SINES = [np.linalg.norm(X[2]) for X in QS]
assert [round(s, 3) for s in SINES] == [0.817, 0.329, 0.086, 0.022]
assert 0.24 < SINES[3] / SINES[2] < 0.27 and min(X[2].min() for X in QS) > 0
T1 = [math.atan2(math.hypot(X[1, 0], X[2, 0]), X[0, 0]) for X in QS]
assert 0.6 < math.tan(T1[3]) / math.tan(T1[2]) < 0.7

ALT = ("A picture in space. A grey horizontal square is the plane of e_1 and e_2. From the origin come two grey "
       "arrows for k = 0, pointing well out of the square, with dotted lines down to it. Dotted paths lead from "
       "their tips through the tips for k = 1 and 2 to a black and an accent arrow for k = 3, which lie almost in "
       "the square.")


@figure("c3-qra-subspace", size=(WIDE, 2.3), view=(-35, 20), alt=ALT)
def subspace(c):
    s = 1.1
    c.polygon3([(-0.3, -s, 0), (s, -s, 0), (s, s, 0), (-0.3, s, 0)], fill="muted", k=0.85, edge="muted")
    O = np.zeros(3)
    c.segment3(O, (0, 0, 1.0), color="muted", width=0.4)
    c.label((0, 0, 1.0), "e_3", pos="above", size="footnotesize")
    c.label((s, 0, 0), "e_1", pos="below", size="footnotesize")
    c.label((0, s, 0), "e_2", pos="above right", size="footnotesize")
    for j, col in ((0, "ink"), (1, "accent")):
        tips = [X[:, j] for X in QS]
        c.arrow3(O, tips[0], color="muted")
        c.segment3(tips[0], (tips[0][0], tips[0][1], 0), color="muted", width=0.4, dash="dotted")
        for p, q in zip(tips[:-1], tips[1:]):
            c.segment3(p, q, color="muted", width=0.5, dash="dotted")
        c.arrow3(O, tips[-1], color=col)
        if j == 1:
            c.label(tips[0], "k = 0", pos="right", size="scriptsize")
        c.label(tips[-1], f"q_{j + 1}", pos="above right", size="footnotesize", halo=True)  # the dotted path ends here
