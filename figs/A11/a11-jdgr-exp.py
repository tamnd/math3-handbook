"""A11, Chapter 3, fig:jdgr-exp. The closed subgroup exp(tN) of U_3 through u = 1 + E12 + E23 + E13, in characteristic 0.

With N = log u = E12 + E23 + (1/2)E13 the matrix exp(tN) = 1 + tN + (t^2/2)N^2 has the (1, 2) entry t and the (1, 3)
entry t/2 + t^2/2. The program computes log u and exp(tN) with exact fractions, checks that exp(mN) = u^m for
m = -2, ..., 3, and checks the (1, 3) entry m(m + 1)/2 of u^m that the picture shows.
"""

from fractions import Fraction as Q

from mhb.figlib import FULL, figure


def mm(x, y):
    return [[sum(x[i][l] * y[l][j] for l in range(3)) for j in range(3)] for i in range(3)]


def add(x, y, c=Q(1)):
    return [[x[i][j] + c * y[i][j] for j in range(3)] for i in range(3)]


ONE = [[Q(int(i == j)) for j in range(3)] for i in range(3)]
U = [[Q(1), Q(1), Q(1)], [Q(0), Q(1), Q(1)], [Q(0), Q(0), Q(1)]]
UINV = [[Q(1), Q(-1), Q(0)], [Q(0), Q(1), Q(-1)], [Q(0), Q(0), Q(1)]]
assert mm(U, UINV) == ONE
N0 = add(U, ONE, Q(-1))
LOG = add(N0, mm(N0, N0), Q(-1, 2))
assert LOG == [[Q(0), Q(1), Q(1, 2)], [Q(0), Q(0), Q(1)], [Q(0), Q(0), Q(0)]]
assert mm(mm(LOG, LOG), LOG) == [[Q(0)] * 3 for _ in range(3)]


def expt(t):
    t = Q(t)
    return add(add(ONE, LOG, t), mm(LOG, LOG), t * t / 2)


def power(m):
    x = ONE
    for _ in range(abs(m)):
        x = mm(x, U if m > 0 else UINV)
    return x


for m in range(-2, 4):
    assert expt(m) == power(m)
    assert power(m)[0][1] == m and power(m)[1][2] == m
    assert power(m)[0][2] == Q(m * (m + 1), 2)
assert expt(Q(1, 3))[0][2] == Q(1, 6) + Q(1, 18)

T0, T1 = -2.6, 2.3
PTS = [(T0 + (T1 - T0) * i / 80, 0.0) for i in range(81)]
PTS = [(t, t / 2 + t * t / 2) for t, _ in PTS]
POW = [(-2, "u^{-2}", "left"), (-1, "u^{-1}", "below left"), (0, "e", "below right"), (1, "u", "right"),
       (2, "u^2", "right")]

ALT = ("A plane with a horizontal axis labelled x_12 and a vertical axis labelled x_13. An upward parabola, drawn in "
       "the accent color, is the curve of the pairs (t, t/2 + t^2/2). Five dots on it: u^-2 at (-2, 1), u^-1 at "
       "(-1, 0), e at (0, 0), u at (1, 1) and u^2 at (2, 3).")


@figure("a11-jdgr-exp", size=(FULL * 0.6, 2.4), alt=ALT)
def exp_curve(c):
    c.segment((-2.9, 0), (2.8, 0), color="muted", width=0.5, arrow="->")
    c.label((2.8, 0), "x_{12}", pos="below", gap=3, color="muted")
    c.segment((0, -0.6), (0, 4.1), color="muted", width=0.5, arrow="->")
    c.label((0, 4.1), "x_{13}", pos="left", gap=3, color="muted")
    c.path(PTS, color="accent", width=1.2)
    for m, name, pos in POW:
        p = (m, m / 2 + m * m / 2)
        c.point(p, r=2.0)
        c.label(p, name, pos=pos, gap=4)
    c.label((1.55, 3.6), r"\exp(tN)", pos="left", gap=4, color="accent")
