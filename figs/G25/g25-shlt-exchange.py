"""G25, Chapter 7, fig:shlt-exchange. A point p outside a maximal singular subspace M, here a plane.

M is drawn as a parallelogram with the corners A, A + U, A + U + V, A + V. The line H = p^perp cap M runs across M from
the point H0 on one side to the point H1 on the opposite side. The plane W = <p, H> is drawn as a parallelogram that
stands on H and contains p. The program checks with exact fractions that H0 and H1 lie on the sides of M and that p
lies inside W.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure

A, U, V = (F(0), F(0)), (F(6), F(0)), (F(2), F(2))      # the plane M
H0 = (A[0] + U[0] * F(1, 3), A[1] + U[1] * F(1, 3))     # on the side from A to A + U
H1 = (A[0] + V[0] + U[0] * F(2, 3), A[1] + V[1] + U[1] * F(2, 3))   # on the side from A + V to A + U + V
UP = (F(-1, 2), F(3))                                  # the second direction of W
P = (H0[0] + (H1[0] - H0[0]) * F(1, 2) + UP[0] * F(3, 4), H0[1] + (H1[1] - H0[1]) * F(1, 2) + UP[1] * F(3, 4))


def add(p, q, k=F(1)):
    return (p[0] + k * q[0], p[1] + k * q[1])


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


# H0 and H1 lie on opposite sides of M
assert cross(U, (H0[0] - A[0], H0[1] - A[1])) == 0
assert cross(U, (H1[0] - A[0] - V[0], H1[1] - A[1] - V[1])) == 0
# p = H0 + s (H1 - H0) + t UP with 0 < s, t < 1
D = (H1[0] - H0[0], H1[1] - H0[1])
s = cross((P[0] - H0[0], P[1] - H0[1]), UP) / cross(D, UP)
t = cross(D, (P[0] - H0[0], P[1] - H0[1])) / cross(D, UP)
assert 0 < s < 1 and 0 < t < 1


def f(p):
    return (float(p[0]), float(p[1]))


M4 = [A, add(A, U), add(add(A, U), V), add(A, V)]
W4 = [H0, H1, add(H1, UP), add(H0, UP)]

ALT = ("A horizontal parallelogram M seen from the side, with a line H across it. A second parallelogram W stands "
       "upright on H and contains a point p above M. W and M have exactly the line H in common.")


@figure("g25-shlt-exchange", size=(FULL * 0.7, 2.4), alt=ALT)
def plot(a):
    a.region([f(q) for q in M4], color="muted", k=0.86, edge="ink")
    a.region([f(q) for q in W4], color="accent", k=0.8, edge="accent")
    a.segment(f(H0), f(H1), width=1.6)
    a.label(f(add(add(A, U), V, F(1, 2))), "M", pos="right", gap=5)
    a.label(f(add(H0, D, F(2, 5))), "H", pos="below right", gap=4)
    a.label(f(add(H0, UP)), "W", pos="left")
    a.point(f(P), "p", pos="right", r=2.0, color="accent")
