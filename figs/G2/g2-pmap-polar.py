"""G2, Chapter 9, fig:pmap-polar. The polar of a point outside a circle.

For the unit circle x^2 + y^2 = z^2, with matrix S = diag(1, 1, -1), the polar of P = [p] is the line [Sp]. For
P = (2.2, 0.6) this is the line 2.2 x + 0.6 y = 1. The program finds the two points T1, T2 where it meets the circle and
checks that the lines PT1 and PT2 are tangent (prop:pmap-polar-symmetry).
"""

import numpy as np

from mhb.figlib import figure

P = np.array([2.2, 0.6])
n = P / np.dot(P, P)                      # the foot of the polar on the line OP
u = np.array([-P[1], P[0]]) / np.linalg.norm(P)
s = np.sqrt(1 - np.dot(n, n))
T1, T2 = n + s * u, n - s * u
for t in (T1, T2):
    assert abs(np.dot(t, t) - 1) < 1e-12 and abs(np.dot(t, P) - 1) < 1e-12
    assert abs(np.dot(P - t, t)) < 1e-12       # the radius is orthogonal to PT

ALT = ("A circle and a point P outside it. The two tangent lines from P touch the circle at T1 and T2. The line "
       "through T1 and T2, drawn in colour, is the polar of P.")


@figure("g2-pmap-polar", size=(3.4, 2.2), alt=ALT)
def polar(c):
    c.circle((0, 0), 1.0, color="ink", width=0.8)
    for t in (T1, T2):
        c.segment(P, t + 0.35 * (t - P), width=0.6)
    c.segment(T1 + 0.35 * (T1 - T2), T2 + 0.35 * (T2 - T1), color="accent", width=1.2)
    c.point((0, 0), "O", pos="below")
    c.point(P, "P", pos="right")
    c.point(T1, "T_1", pos="above right")
    c.point(T2, "T_2", pos="left", halo=True)
