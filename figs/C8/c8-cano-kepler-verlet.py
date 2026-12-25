"""C8, Chapter 8, fig:cano-kepler-verlet. The running Kepler orbit by Störmer-Verlet over 1000 periods.

m = k = 1, q(0) = (1, 0), p(0) = (0, 1.2), 200 steps in a period. The program asserts the largest energy error
4.45e-4 for the first period and for the whole run, the angular momentum 1.2 to 1e-11, and the turn -3.09 of the
Runge-Lenz vector.
"""

import math

from mhb.figlib import figure, style

E0 = 1.44 / 2 - 1
A = -1 / (2 * E0)
ECC = math.sqrt(1 + 2 * E0 * 1.44)
T = 2 * math.pi * A**1.5
assert abs(E0 + 0.28) < 1e-12 and abs(ECC - 0.44) < 1e-12 and abs(T - 14.993321) < 5e-7
N, H = 200, T / 200


def simulate():
    x, y, u, v = 1.0, 0.0, 0.0, 1.2
    top, keep, turn, old = [], {}, 0.0, 0.0
    r3 = (x * x + y * y) ** 1.5
    for per in range(1, 1001):
        big, pts = 0.0, [(x, y)]
        for _ in range(N):
            u, v = u - H / 2 * x / r3, v - H / 2 * y / r3
            x, y = x + H * u, y + H * v
            r = math.hypot(x, y)
            r3 = r**3
            u, v = u - H / 2 * x / r3, v - H / 2 * y / r3
            big = max(big, abs((u * u + v * v) / 2 - 1 / r - E0))
            pts.append((x, y))
        top.append(big)
        m = x * v - y * u
        assert abs(m - 1.2) < 1e-11
        ang = math.atan2(-u * m - y / r, v * m - x / r)
        turn += (ang - old + math.pi) % (2 * math.pi) - math.pi
        old = ang
        if per in (1, 250, 500):
            keep[per] = pts
        if per in (2, 251, 501):  # a short overlap, since the computed period is a little longer than T
            keep[per - 1] += pts[1:4]
    return top, keep, turn


TOP, KEEP, TURN = simulate()
assert abs(TOP[0] - 4.45e-4) < 5e-7 and abs(max(TOP) - 4.45e-4) < 5e-7
assert abs(TURN + 3.09) < 5e-3
ELL = [(A * (ECC - math.cos(t)) + 0.0, A * math.sqrt(1 - ECC**2) * math.sin(t))
       for t in (2 * math.pi * k / 180 for k in range(181))]
ELL = [(-x, y) for x, y in ELL]
assert min(abs(math.hypot(x - 1, y)) for x, y in ELL) < 1e-12

ALT = ("Left: three ellipses of the same shape with a common focus. The first agrees with a dashed ellipse, and the other "
       "two are turned clockwise by about 44 and 88 degrees. Right: the largest energy error of each period over the "
       "number of the period, a level line a little above 4 times ten to the minus 4.")


@figure("c8-cano-kepler-verlet", size=(5.3, 2.6), panels=2, share=False, ratios=(1.0, 1.1), aspect="equal", alt=ALT)
def kepler(a, b):
    a.view(-3.0, 2.1, -2.0, 2.9)
    for k, per in enumerate((1, 250, 500)):
        a.path(KEEP[per], color=f"series{k + 1}", width=style.CURVE if k else 2.2)
    a.path(ELL, color="ink", width=style.VECTOR, dash="dashed")
    a.point((0, 0), r=2.2)
    a.label((-2.45, -0.75), "1", pos="left", color="series1", gap=2)
    a.label((-2.22, 1.15), "250", pos="left", color="series2", gap=2)
    a.label((1.2, 1.9), "500", pos="right", color="series3", gap=2)
    b.aspect = "auto"
    b.axes(0, 1120, 0, 5.2, xlabel=r"\text{period}", ylabel=r"10^4 \max\lvert E - E(0)\rvert", xticks=(500, 1000),
           yticks=(1, 2, 3, 4), over=0.4, zero="")
    b.curve([(k + 1, 1e4 * TOP[k]) for k in range(0, 1000, 3)], color="series1")
