"""N10, Chapter 2, fig:hgr-cycle. A saddle cycle in space and its Poincare map.

The system is r' = 0.1 r (1 - r^2), theta' = 1, z' = 0.1 z in cylindrical coordinates (eq:hgr-saddle-cycle). The
circle r = 1, z = 0 is a periodic orbit of period 2 pi. With s = r^2 the radial equation is s' = 0.2 s (1 - s), so
    r(t)^2 = s0 e^{0.2 t} / (1 - s0 + s0 e^{0.2 t}),    z(t) = z0 e^{0.1 t}.
The Poincare map on theta = 0 is P(r, z) = (r(2 pi), z(2 pi)), and DP(1, 0) = diag(e^{-0.4 pi}, e^{0.2 pi}), with the
multipliers 0.2846 and 1.8745. The program checks the solution against the differential equation, the multipliers
by central differences, and that the orbits of panel (b) approach r = 1 while z grows.
"""

import math

from mhb.figlib import FULL, figure, style


def flow(r0, z0, t):
    s0, e = r0 * r0, math.exp(0.2 * t)
    return math.sqrt(s0 * e / (1 - s0 + s0 * e)), z0 * math.exp(0.1 * t)


def P(r, z):
    return flow(r, z, 2 * math.pi)


h = 1e-6
for r0, z0 in [(0.4, 0.1), (1.5, -0.2)]:
    for t in (0.5, 3.0):
        a, b = flow(r0, z0, t - h), flow(r0, z0, t + h)
        r, z = flow(r0, z0, t)
        assert abs((b[0] - a[0]) / (2 * h) - 0.1 * r * (1 - r * r)) < 1e-7
        assert abs((b[1] - a[1]) / (2 * h) - 0.1 * z) < 1e-7
h = 1e-5
MS = (P(1 + h, 0)[0] - P(1 - h, 0)[0]) / (2 * h)
MU = (P(1, h)[1] - P(1, -h)[1]) / (2 * h)
assert abs(MS - math.exp(-0.4 * math.pi)) < 1e-8 and abs(MU - math.exp(0.2 * math.pi)) < 1e-8
assert round(MS, 4) == 0.2846 and round(MU, 4) == 1.8745


def xyz(r, z, t):
    return (r * math.cos(t), r * math.sin(t), z)


def solution(r0, z0, turns, n=110):
    ts = [2 * math.pi * turns * k / (n * turns) for k in range(n * turns + 1)]
    return [xyz(*flow(r0, z0, t), t) for t in ts]


CYC = [xyz(1, 0, 2 * math.pi * k / 120) for k in range(121)]
IN = solution(0.3, 0.0, 2)
OUT = solution(1.7, 0.0, 2)
UP = solution(1.0, 0.24, 2)
DOWN = solution(1.0, -0.24, 2)
assert abs(UP[-1][2] - 0.24 * MU ** 2) < 1e-12

R0, R1, Z0, Z1 = 0.5, 1.5, -0.7, 0.7
STARTS = [(0.52, 0.05), (0.52, -0.12), (1.48, 0.12), (1.48, -0.05), (0.52, 0.0), (1.48, 0.0)]
ORBITS = []
for p in STARTS:
    O = [p]
    while abs(P(*O[-1])[1]) <= Z1 and len(O) < 8:
        O.append(P(*O[-1]))
    ORBITS.append(O)
    assert len(O) >= 3
    assert all(abs(q[0] - 1) < abs(o[0] - 1) and abs(q[1]) >= abs(o[1]) for o, q in zip(O, O[1:]))

ALT = ("Two panels. Left, in space: an accent circle of radius 1 in the horizontal plane; two grey solutions in the "
       "same plane spiral onto it, one from inside and one from outside, and two grey solutions on the vertical "
       "cylinder through the circle wind away from it, one up and one down. Right: the (r, z) plane with an accent "
       "horizontal line z = 0 and an accent vertical line r = 1 crossing at the saddle (1, 0); dots of six orbits "
       "run in towards the vertical line and then up or down along it, two of them along "
       "the horizontal line, with arrows between consecutive dots.")


@figure("n10-hgr-cycle", size=(FULL, 2.6), panels=2, share=False, ratios=(1.1, 1), view=(-55, 28), alt=ALT)
def cycle(a, b):
    a.axes3((1.9, 1.9, 0.8))
    a.path(IN, color="muted", width=style.VECTOR)
    a.path(OUT, color="muted", width=style.VECTOR)
    a.path(UP, color="muted", width=style.VECTOR)
    a.path(DOWN, color="muted", width=style.VECTOR)
    a.path(CYC, color="accent", width=style.CURVE)
    a.caption = "the flow"
    b.axes(R0 - 0.1, R1 + 0.05, Z0 - 0.08, Z1, xticks=[0.5, 1, 1.5], yticks=[-0.5, 0, 0.5], xlabel="r", ylabel="z",
           origin=(R0 - 0.1, Z0 - 0.08), zero="")
    b.segment((R0, 0), (R1, 0), color="accent", width=style.CURVE)
    b.segment((1, Z0), (1, Z1), color="accent", width=style.CURVE)
    for O in ORBITS:
        for p, q in zip(O, O[1:]):
            if math.dist(p, q) > 0.05:
                b.arrow(p, q, color="ink", width=style.AXIS)
        for p in O:
            b.point(p, r=1.2)
    b.point((1, 0), r=1.6, color="accent")
    b.caption = "the Poincaré map $P$"
