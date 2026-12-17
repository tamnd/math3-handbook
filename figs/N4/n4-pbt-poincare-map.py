"""N4, Chapter 12, fig:pbt-poincare-map. The Poincare map of the van der Pol system with mu = 1 on the positive x axis,
computed with alg:pbt-poincare-map (pbtkit.ret, rk4 with h = 0.004 and the secant method at the crossing).

The program evaluates P at 60 points of (0, 4], checks that P does not decrease (beyond s = 2.5 it is flat, at
2.00875 to five places), that P(s) > s below the fixed point and P(s) < s above it, that the fixed point is s* = 2.0086 to four places, and that the central difference of P at s*
gives log P'(s*) = -7.059 to 0.02, the value the Go test checks. The steps of panel (a) are the iterates from 0.2.
"""

import math

import numpy as np
from n4kit import draw_orbit, frame
from pbtkit import crossings, cycle, ret, vdp

from mhb.figlib import WIDE, figure, style

F = vdp(1.0)
H = 0.004
S, T, CYC = cycle(F, (0, 0), (1, 0), 1.5, 2.5, H)
assert abs(S - 2.0086) < 1e-4, S
SS = np.linspace(0.02, 4.0, 60)
PS = np.array([ret(F, (0, 0), (1, 0), s, H)[0] for s in SS])
assert np.all(np.diff(PS) > -1e-9)
assert np.all((PS > SS)[SS < S - 0.01]) and np.all((PS < SS)[SS > S + 0.01])
D = 0.01
SLOPE = (ret(F, (0, 0), (1, 0), S + D, H)[0] - ret(F, (0, 0), (1, 0), S - D, H)[0]) / (2 * D)
assert abs(math.log(SLOPE) + 7.059) < 0.02, math.log(SLOPE)
Q, ORB = crossings(F, (0, 0), (1, 0), 0.2, H, 3)
STEPS = [(Q[0], 0.0)]
for x, y in zip(Q, Q[1:]):
    STEPS += [(x, y), (y, y)]
BOX = (-2.7, 2.7, -2.9, 2.9)

ALT = ("Two panels. Left: a square graph on [0, 4] with a dashed diagonal and a curve that rises steeply from the "
       "origin, crosses the diagonal at about 2 and then runs almost flat. A staircase from 0.2 climbs to the "
       "crossing in two steps. Right: a grey orbit spirals out from near the origin onto an accent closed loop, "
       "with dots on the positive horizontal axis at the crossings.")


@figure("n4-pbt-poincare-map", size=(WIDE, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def poincare_map(a, b):
    a.view(-0.3, 4.6, -0.3, 3.4)
    a.axes(0, 4.1, 0, 2.9, xlabel="s", ylabel="P(s)", xticks=[1, 2, 3, 4], yticks=[1, 2], zero="0")
    a.path([(0.0, 0.0), (2.9, 2.9)], color="muted", width=style.CTRL, dash="dashed")
    a.path([(0.0, 0.0)] + [(float(s), float(p)) for s, p in zip(SS, PS)], color="ink", width=style.CURVE)
    a.path([(float(x), float(y)) for x, y in STEPS], color="accent", width=style.VECTOR)
    a.point((S, S), "s^*", pos="above left", color="accent", r=1.8)
    a.caption = "the map"
    frame(b, *BOX)
    b.caption = "the orbit"
    draw_orbit(b, ORB[::4], BOX, at=0.2, color="muted")
    b.path([tuple(map(float, p)) for p in CYC[::6]], color="accent", width=style.CURVE, closed=True)
    for q in Q:
        b.point((q, 0), color="ink", r=1.6)
