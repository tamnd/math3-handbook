"""N7, Chapter 5, fig:omap-approximation. The successive approximation of the open mapping theorem.

Step 2 starts from y with ||y|| < delta and picks x_1, x_2, ... with ||x_k|| < 2^(1-k) and
||y - T(x_1 + ... + x_k)|| < delta 2^(-k). Here T(a, b) = (a, 0.8 b) on the plane with the Euclidean norm, so T maps
the unit ball onto a set that contains the ball of radius delta = 0.8. Let y = (0.7, 0.2). The errors
r_k = y - T s_k turn on a spiral, r_k = 0.45 R r_(k-1) with r_0 = y and R the rotation by 1 radian, and
x_k = T^(-1)(r_(k-1) - r_k). The program checks |r_k| < delta 2^(-k) and ||x_k|| < 2^(1-k), and that the partial
sums s_k converge to the point x = T^(-1) y with ||x|| < 2.
"""

import math

from mhb.figlib import FULL, figure

Y = (0.7, 0.2)
K = 7
DELTA = 0.8
CO, SI = math.cos(1.0), math.sin(1.0)


def T(p):
    return (p[0], DELTA * p[1])


def Tinv(p):
    return (p[0], p[1] / DELTA)


R = [Y]
for _ in range(K):
    a, b = R[-1]
    R.append((0.45 * (CO * a - SI * b), 0.45 * (SI * a + CO * b)))
XS = [Tinv((R[k - 1][0] - R[k][0], R[k - 1][1] - R[k][1])) for k in range(1, K + 1)]
S = [(0.0, 0.0)]
for x in XS:
    S.append((S[-1][0] + x[0], S[-1][1] + x[1]))
assert all(math.hypot(*R[k]) < DELTA * 2 ** -k for k in range(K + 1))
assert all(math.hypot(*XS[k - 1]) < 2 ** (1 - k) for k in range(1, K + 1))
X = Tinv(Y)
assert math.hypot(*X) < 2 and math.hypot(S[-1][0] - X[0], S[-1][1] - X[1]) < 0.01
TS = [T(s) for s in S]

ALT = ("Two panels. Left, the space X: a broken line from the origin through the partial sums s_1, s_2, s_3 and so "
       "on, with steps that shrink by half each time, ending near a point x. Right, the space Y: the images of the "
       "partial sums approach the point y on a spiral. Dashed circles about y of the radii 0.4, 0.2 and 0.1 show "
       "that the k-th image lies within 0.8 times 2^(-k) of y.")


@figure("n7-omap-approximation", size=(FULL, 2.2), panels=2, share=False, aspect="equal", alt=ALT)
def approximation(left, right):
    left.view(-0.15, 1.15, -0.25, 0.65)
    left.point((0, 0), r=1.2)
    left.label((0, 0), "0", pos="below left", size="scriptsize", gap=1.5)
    left.path(S, color="series1", width=0.8)
    for k in range(1, 4):
        left.point(S[k], r=1.3, color="series1")
    for k, pos in ((1, "below right"), (2, "left")):
        left.label(S[k], f"s_{k}", pos=pos, size="scriptsize", color="series1", gap=2)
    left.point(X, r=1.5, color="series3")
    left.label(X, "x", pos="left", size="scriptsize", color="series3", gap=2)
    left.caption = r"in $X$: $s_k = x_1 + \dots + x_k$, $\lVert x_k \rVert < 2^{1-k}$"
    right.view(-0.15, 1.15, -0.25, 0.65)
    right.point((0, 0), r=1.2)
    right.label((0, 0), "0", pos="below left", size="scriptsize", gap=1.5)
    for k in range(1, 4):
        right.circle(Y, DELTA * 2 ** -k, color="muted", width=0.5, dash="dashed")
    right.path(TS, color="series2", width=0.8)
    for k in range(1, 4):
        right.point(TS[k], r=1.3, color="series2")
    right.label(TS[1], "Ts_1", pos="above left", size="scriptsize", color="series2", gap=2)
    d = (TS[2][0] - Y[0], TS[2][1] - Y[1])
    t = 0.3 * DELTA / 0.8 / math.hypot(*d)
    right.label((Y[0] + t * d[0], Y[1] + t * d[1]), "Ts_2", pos="center", size="scriptsize", color="series2")
    right.point(Y, r=1.5, color="series3")
    right.label(Y, "y", pos="left", size="scriptsize", color="series3", gap=1.5)
    right.caption = r"in $Y$: $\lVert y - T s_k \rVert < \delta 2^{-k}$"
