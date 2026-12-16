"""G2, Chapter 2, fig:ipl-rotations. The product of two rotations.

P = (0, 0) and Q = (2.4, 0) lie on the line l (the x-axis). The line m passes through P at the angle -alpha/2, and the
line n passes through Q at the angle beta/2, with alpha = 100 and beta = 80 degrees. They meet at R below l. Then
rho_P = sigma_l sigma_m and rho_Q = sigma_n sigma_l, and the program checks that rho_Q rho_P is the rotation about R by
alpha + beta.
"""

import math

import numpy as np

from mhb.figlib import figure


def rot(t):
    return np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])


def reflect(x, p, u):
    u = np.asarray(u, float) / np.linalg.norm(u)
    n = np.array([-u[1], u[0]])
    return x - 2 * ((x - p) @ n) * n


al, be = math.radians(100), math.radians(80)
P, Q = np.array([0.0, 0.0]), np.array([2.4, 0.0])
um = np.array([math.cos(-al / 2), math.sin(-al / 2)])
un = np.array([math.cos(be / 2), math.sin(be / 2)])
# R = P + t um = Q + s un
t, s = np.linalg.solve(np.column_stack([um, -un]), Q - P)
R = P + t * um
assert R[1] < 0

rng = np.random.default_rng(1)
for x in rng.normal(size=(5, 2)):
    rp = P + rot(al) @ (x - P)
    assert np.allclose(rp, reflect(reflect(x, P, um), P, (1, 0)))
    rq = Q + rot(be) @ (rp - Q)
    assert np.allclose(rq, reflect(reflect(rp, Q, (1, 0)), Q, un))
    assert np.allclose(rq, R + rot(al + be) @ (x - R))

ALT = ("A horizontal line l through two points P and Q. A line m through P goes down to the right at the angle alpha "
       "over 2 to l, and a line n through Q goes down to the left at the angle beta over 2. The lines m and n meet "
       "at a point R below l, the third vertex of the triangle PQR.")


@figure("g2-ipl-rotations", size=(3.2, 2.1), alt=ALT)
def rotations(c):
    c.view(-0.9, 3.3, -2.0, 0.75)
    c.line(P, Q, color="ink")
    c.line(P, R, color="ink")
    c.line(Q, R, color="ink")
    c.region([P, Q, R], color="light")
    c.label((3.15, 0), r"\ell", pos="below")
    c.label(P - 0.55 * um, "m", pos="above right")
    c.label(Q + 0.55 * un, "n", pos="below right")
    c.point(P, "P", pos="above right")
    c.point(Q, "Q", pos="above left")
    c.point(R, "R", pos="below", color="accent")
    c.angle(P, R, Q, label=r"\alpha/2", r=22)
    c.angle(Q, P, R, label=r"\beta/2", r=22)
