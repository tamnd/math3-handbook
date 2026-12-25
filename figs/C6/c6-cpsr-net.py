"""C6, Chapter 10, fig:cpsr-net. A net with rho = 1/2 on the unit circle, with 12 points.

The program checks that two points have a distance of at least 1/2, that each point of the circle has a distance less
than 1/2 from the net, and that the bound (1 + 2/rho)^2 is 25.
"""

import math

from mhb.figlib import FULL, figure

RHO, COUNT = 0.5, 12
Q = [(math.cos(2 * math.pi * i / COUNT), math.sin(2 * math.pi * i / COUNT)) for i in range(COUNT)]
assert all(math.dist(Q[i], Q[j]) >= RHO for i in range(COUNT) for j in range(i))
assert all(min(math.dist((math.cos(t / 200), math.sin(t / 200)), q) for q in Q) < RHO for t in range(1257))
assert (1 + 2 / RHO) ** 2 == 25

ALT = ("The unit circle with 12 equally spaced points. Around each point is a small shaded circle of radius 1/4, and "
       "neighbors do not touch. A dashed circle of radius 5/4 touches all small circles from outside.")


@figure("c6-cpsr-net", size=(FULL * 0.5, 2.3), aspect="equal", alt=ALT)
def net(a):
    turn = [2 * math.pi * i / 90 for i in range(90)]
    a.path([(1.25 * math.cos(t), 1.25 * math.sin(t)) for t in turn], closed=True, color="muted", width=0.8,
           dash="dashed")
    for x, y in Q:
        a.region([(x + 0.25 * math.cos(t), y + 0.25 * math.sin(t)) for t in turn[::3]], edge="muted")
    a.path([(math.cos(t), math.sin(t)) for t in turn], closed=True, color="ink", width=1.0)
    for q in Q:
        a.point(q, color="accent", r=1.8)
