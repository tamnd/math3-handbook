"""N10, Chapter 2, fig:hgr-time-one. A saddle flow and the orbits of its time-one map.

The system x' = -x, y' = y + x^2 has the solution x = a e^{-t}, y = (b + a^2/3) e^t - (a^2/3) e^{-2t} through (a, b),
so (y + x^2/3) x is constant along solutions. The stable curve is y = -x^2/3 and the unstable curve is the y axis.
The time-one map is (x, y) -> (x/e, e y + (e - e^{-2}) x^2/3). The program checks the solution against the
differential equation, checks that the time-one map is the solution at t = 1, and checks that the dots of panel (b)
lie on the level curves of panel (a).
"""

import math

from n10tick import halo_ticks

from mhb.figlib import FULL, figure, style

E = math.e
W = 1.5


def sol(a, b, t):
    return (a * math.exp(-t), (b + a * a / 3) * math.exp(t) - a * a / 3 * math.exp(-2 * t))


def one(p):
    x, y = p
    return (x / E, E * y + (E - E ** -2) * x * x / 3)


def back(p):
    """The inverse of the time-one map."""
    x = p[0] * E
    return (x, (p[1] - (E - E ** -2) * x * x / 3) / E)


def K(p):
    return (p[1] + p[0] ** 2 / 3) * p[0]


# the solution satisfies the differential equation, and the time-one map is the solution at t = 1
for a, b in [(0.7, -0.4), (-1.2, 0.3), (0.2, 1.0)]:
    for t in (-0.5, 0.0, 0.8):
        h = 1e-6
        p, q, r = sol(a, b, t - h), sol(a, b, t), sol(a, b, t + h)
        assert abs((r[0] - p[0]) / (2 * h) + q[0]) < 1e-6
        assert abs((r[1] - p[1]) / (2 * h) - q[1] - q[0] ** 2) < 1e-6
    s = sol(a, b, 1.0)
    assert max(abs(u - v) for u, v in zip(s, one((a, b)))) < 1e-12
    assert max(abs(u - v) for u, v in zip(back(one((a, b))), (a, b))) < 1e-12


def inside(p):
    return abs(p[0]) <= W and abs(p[1]) <= W


def level(k, sx):
    """The part inside the window of the curve (y + x^2/3) x = k on the side sx of the y axis."""
    pts = []
    for i in range(1, 121):
        x = sx * W * i / 120
        p = (x, k / x - x * x / 3)
        if inside(p):
            pts.append(p)
    return pts


KS = [0.03, 0.12, 0.4]
# starting points of the dotted orbits: one on each side of the stable curve, at x = 1.45 and x = -1.45
STARTS = [(sx * 1.45, sy * k / 1.45 - 1.45 ** 2 / 3) for k in (0.03, 0.12) for sx in (1, -1) for sy in (1, -1)]
ORBITS = []
for z in STARTS:
    P = [z]
    while inside(one(P[-1])):
        P.append(one(P[-1]))
    ORBITS.append(P)
    assert len(P) >= 3
    assert all(abs(K(p) - K(z)) < 1e-12 for p in P)

ALT = ("Two square panels over the same window. Left: the saddle of x' = -x, y' = y + x squared. The vertical axis is "
       "the unstable curve, a parabola opening downward through the origin is the stable curve, and grey curves of "
       "the form (y + x squared over 3) times x = const run in along the parabola and out along the axis, with "
       "arrows. Right: the same curves dashed, with dots marking the points that eight solutions pass at whole "
       "times; consecutive dots grow farther apart as they leave along the vertical axis.")


def frame(c):
    c.axes(-W, W, -W, W, xticks=[-1, 1], yticks=[-1, 1], zero="")


@figure("n10-hgr-time-one", size=(FULL, 2.7), panels=2, share=False, alt=ALT)
def time_one(a, b):
    for c, dash, w in ((a, "solid", style.VECTOR), (b, "dashed", style.CTRL)):
        frame(c)
        for k in KS:
            for sx in (1, -1):
                for sk in (1, -1):
                    c.path(level(sk * k, sx), color="muted", width=w, dash=dash)
        c.function(lambda x: -x * x / 3, -W, W, n=61, color="accent", width=style.CURVE)
        c.segment((0, -W), (0, W), color="accent", width=style.CURVE)
        c.point((0, 0), r=1.4)
    # arrows along the curves of panel (a): a short step of the flow from a point on each curve
    for k in KS:
        for sx in (1, -1):
            for sk in (1, -1):
                x = sx * 0.55
                p = (x, sk * k / x - x * x / 3)
                if inside(p):
                    q = sol(p[0], p[1], 0.12)
                    a.arrow(p, q, color="ink", width=style.VECTOR)
    for sx in (1, -1):
        a.arrow((sx * 1.2, -0.48), (sx * 1.0, -1 / 3), color="ink", width=style.VECTOR)
        a.arrow((0, sx * 0.6), (0, sx * 0.85), color="ink", width=style.VECTOR)
    a.caption = "solutions"
    for P in ORBITS:
        for p in P:
            b.point(p, r=1.3, color="ink")
    halo_ticks(a, b)
    b.caption = "time-one map"
