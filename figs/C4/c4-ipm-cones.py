"""C4, Chapter 9, fig:ipm-cones. The two cones of conic programming in space.

(a) The second-order cone {(x, y, t) : sqrt(x^2 + y^2) <= t}, cut at t = 1. (b) The cone of positive semidefinite
2 x 2 matrices [[x, y], [y, z]], the set x >= 0, z >= 0, xz >= y^2, cut at the trace x + z = 2. With u = (x + z)/2
and v = (x - z)/2 the condition reads v^2 + y^2 <= u^2, so it is a second-order cone turned by 45 degrees; the cut is
the ellipse x = 1 + cos a, y = sin a, z = 1 - cos a. The program checks that every point of that rim has the
determinant xz - y^2 = 0 and the trace 2, and that the identity matrix, the point (1, 0, 1), lies inside."""

import math

from mhb.figlib import WIDE, figure

N = 48
O = (0, 0, 0)
SOC = [(math.cos(2 * math.pi * k / N), math.sin(2 * math.pi * k / N), 1.0) for k in range(N)]
PSD = [(1 + math.cos(2 * math.pi * k / N), math.sin(2 * math.pi * k / N), 1 - math.cos(2 * math.pi * k / N))
       for k in range(N)]
assert all(abs(x * z - y * y) < 1e-12 and abs(x + z - 2) < 1e-12 for x, y, z in PSD)
assert 1 * 1 - 0 > 0 and min(math.hypot(p[0], p[1]) - p[2] for p in SOC) > -1e-12

ALT = ("Two panels in space. (a) An upright round cone with its tip at the origin and the unit disc at height 1 as "
       "its top: the second-order cone. (b) A round cone with its tip at the origin whose axis leans along the "
       "direction (1, 0, 1), between the x axis and the z axis, cut by the plane x + z = 2: the cone of positive "
       "semidefinite 2 by 2 matrices. Its boundary touches the x axis and the z axis, where y = 0 and one of x or z "
       "is 0.")


@figure("c4-ipm-cones", size=(WIDE, 2.2), panels=2, view=(-60, 18), alt=ALT)
def cones(a, b):
    a.axes3((1.3, 1.3, 1.45), labels=("x", "y", "t"))
    for k in range(N):
        a.polygon3([O, SOC[k], SOC[(k + 1) % N]], k=0.85, opacity=0.6, edge=None)
        a.segment3(SOC[k], SOC[(k + 1) % N], color="ink", width=0.7)
    for k in range(0, N, 6):
        a.segment3(O, SOC[k], color="muted", width=0.3)
    a.caption = r"$\sqrt{x^2 + y^2} \le t$"
    b.axes3((2.2, 1.3, 2.2), labels=("x", "y", "z"))
    for k in range(N):
        b.polygon3([O, PSD[k], PSD[(k + 1) % N]], k=0.85, opacity=0.6, edge=None)
        b.segment3(PSD[k], PSD[(k + 1) % N], color="ink", width=0.7)
    for k in range(0, N, 6):
        b.segment3(O, PSD[k], color="muted", width=0.3)
    b.caption = r"$\begin{bmatrix} x & y \\ y & z \end{bmatrix} \succeq 0$"
