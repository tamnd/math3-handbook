"""G2, Chapter 8, fig:rpp-desargues. Desargues's theorem.

The triangles ABC and A'B'C' are in perspective from O: the lines AA', BB', CC' pass through O. The pairs of
corresponding sides meet at P = AB . A'B', Q = AC . A'C' and R = BC . B'C', and these three points lie on one line.
The program computes P, Q, R by cross products in homogeneous coordinates and checks that their determinant is 0.
"""

import numpy as np

from mhb.figlib import figure

O = np.array([0.0, 0.0])
DIR = {"A": np.array([1.0, 0.33]), "B": np.array([1.0, -0.09]), "C": np.array([1.0, -0.56])}
T1 = {"A": 2.47, "B": 2.04, "C": 1.18}
T2 = {"A": 3.2, "B": 3.01, "C": 2.27}
X = {k: O + T1[k] * DIR[k] for k in DIR}
Y = {k: O + T2[k] * DIR[k] for k in DIR}


def h(p):
    return np.array([p[0], p[1], 1.0])


def meet(p, q, r, s):
    v = np.cross(np.cross(h(p), h(q)), np.cross(h(r), h(s)))
    return v[:2] / v[2]


P = meet(X["A"], X["B"], Y["A"], Y["B"])
Q = meet(X["A"], X["C"], Y["A"], Y["C"])
R = meet(X["B"], X["C"], Y["B"], Y["C"])
assert abs(np.linalg.det(np.array([h(P), h(Q), h(R)]))) < 1e-9

ALT = ("Three lines leave a point O on the left. Each carries two points: A and A', B and B', C and C'. The "
       "triangles ABC and A'B'C' are drawn. Their sides AB and A'B' are extended to meet at P, AC and A'C' at Q, and "
       "BC and B'C' at R. The points P, Q and R lie on one line, drawn thick and black.")


@figure("g2-rpp-desargues", size=(3.4, 3.4), alt=ALT)
def desargues(c):
    for k in DIR:
        c.segment(O, Y[k] + 0.12 * DIR[k], color="muted", width=0.6)
    for t, col in ((X, "series1"), (Y, "series2")):
        c.polygon([t["A"], t["B"], t["C"]], color=col, width=1.0)
    for (a, b), m in ((("A", "B"), P), (("A", "C"), Q), (("B", "C"), R)):
        for t in (X, Y):
            far = t[a] if np.linalg.norm(t[a] - m) > np.linalg.norm(t[b] - m) else t[b]
            c.helper(far, m)
    c.segment(P + 0.12 * (P - R), R + 0.12 * (R - P), color="ink", width=1.2)
    c.point(O, "O", pos="left")
    for k in DIR:
        c.point(X[k], k, pos="above left" if k != "C" else "below left", color="series1")
        c.point(Y[k], k + "'", pos="above left" if k != "C" else "below left", color="series2", halo=k == "B")
    c.point(P, "P", pos="right")
    c.point(Q, "Q", pos="right")
    c.point(R, "R", pos="right")
