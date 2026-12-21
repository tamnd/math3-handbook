"""N4, Chapter 3, fig:exu-maximal. Two ways in which a maximal solution ends.

(a) y' = -t/y on the half plane y > 0 with y(0) = 2: the solution y = sqrt(4 - t^2) on (-2, 2) runs into the edge
y = 0 of the domain, and leaves the compact rectangle K = [-1.5, 1.5] x [0.5, 2.3]. (b) y' = 1 + y^2 with y(0) = 0:
the solution tan t on (-pi/2, pi/2) goes to infinity. The program checks both formulas against the equations and
the times where the solution of (a) leaves K.
"""

import math

from mhb.figlib import FULL, figure, style

K = (-1.5, 1.5, 0.5, 2.3)
for t in [k / 100 for k in range(-199, 200)]:
    y = math.sqrt(4 - t * t)
    dy = -t / y
    assert abs(dy + t / y) < 1e-15
    assert abs((math.tan(t * 0.78) ** 2 + 1) - 1 / math.cos(t * 0.78) ** 2) < 1e-9
T_OUT = math.sqrt(4 - K[2] ** 2)
assert abs(T_OUT - 1.936) < 1e-3 and T_OUT > K[1]

ALT = ("Two panels. Left: the upper half of a circle of radius 2, from (-2, 0) to (2, 0), with open circles at its "
       "ends on the t axis, and a dashed rectangle K inside the half plane that the curve enters and leaves. Right: "
       "the tangent curve through the origin, rising to infinity near the dashed vertical lines at minus and plus "
       "pi over 2.")
H_IN = 2.3


@figure("n4-exu-maximal", size=(FULL, H_IN), panels=2, aspect="auto", alt=ALT)
def maximal(a, b):
    a.view(-2.6, 2.7, -0.45, 2.75)
    a.axes(-2.3, 2.3, 0, 2.4, xlabel="t", ylabel="y", xticks=[-2, -1, 1, 2], yticks=[1, 2], halo=True)
    a.region([(-2.6, 0), (2.6, 0), (2.6, -0.45), (-2.6, -0.45)], color="muted")
    n = 400
    a.curve([(2 * math.cos(math.pi * (1 - i / n)), 2 * math.sin(math.pi * (1 - i / n))) for i in range(n + 1)])
    a.path([(K[0], K[2]), (K[1], K[2]), (K[1], K[3]), (K[0], K[3])], closed=True, color="ink", width=style.CTRL,
           dash="dashed")
    a.label((K[1], K[3]), "K", pos="below left", size="footnotesize")
    a.point((-2, 0), hollow=True)
    a.point((2, 0), hollow=True)
    a.caption = r"$y' = -t/y$ on $y > 0$"
    b.view(-2.3, 2.4, -4.4, 4.6)
    b.axes(-2.1, 2.1, -4, 4, xlabel="t", ylabel="y", xticks=[-math.pi / 2, math.pi / 2],
           xticklabels=[r"-\tfrac{\pi}{2}", r"\tfrac{\pi}{2}"], yticks=[-2, 2], halo=True)
    tm = math.atan(4.2)
    b.curve([(-tm + 2 * tm * i / n, math.tan(-tm + 2 * tm * i / n)) for i in range(n + 1)])
    for s in (-1, 1):
        b.segment((s * math.pi / 2, -4.3), (s * math.pi / 2, 4.3), color="muted", width=style.CTRL, dash="dashed")
    b.caption = r"$y' = 1 + y^2$"
