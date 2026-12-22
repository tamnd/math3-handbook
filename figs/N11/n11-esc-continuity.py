"""N11, Chapter 6, fig:esc-continuity. The norm of the inverse of L_t in the maximum norm, for two families.

(a) L_t u = -(1 + tx) u''. The inverse is positive, so its norm is the maximum of the solution for f = 1. With the
norm sup |u''| on X the constants of thm:esc-continuity are K = 1, |L_0| = 1, |L_1| = 2, so the step is 1/6.
(b) L_t u = -u'' - 20 t u. The norm is the maximum over x of the integral of |G(x, y)|, with the Green's function
of ex:esc-walk-stops. The steps are 1/(40 norm), as in alg:esc-continuation. The program checks the value 1/8 at
t = 0 and the closed formula below the pole.
"""

import math

from mhb.figlib import FULL, figure

M = 200


def first(t):
    """Maximum over x of the integral of G(x, y)/(1 + t y)."""
    ys = [(i + 0.5) / M for i in range(M)]
    w = [1 / (1 + t * y) / M for y in ys]
    return max(sum(q * min(x, y) * (1 - max(x, y)) for y, q in zip(ys, w)) for x in (i / 40 for i in range(41)))


def second(t):
    if t == 0:
        return 0.125
    k = math.sqrt(20 * t)
    ys = [(i + 0.5) / M for i in range(M)]
    return max(sum(abs(math.sin(k * min(x, y)) * math.sin(k * (1 - max(x, y)))) for y in ys) / M
               for x in (i / 40 for i in range(41))) / abs(k * math.sin(k))


POLE = math.pi ** 2 / 20
assert abs(first(0) - 0.125) < 1e-4
for T in (0.1, 0.3, 0.45):
    assert abs(second(T) - (1 / math.cos(math.sqrt(20 * T) / 2) - 1) / (20 * T)) < 2e-3 * second(T)
STEPS = [0.0]
for _ in range(12):
    STEPS.append(STEPS[-1] + 1 / (40 * second(STEPS[-1])))
assert abs(STEPS[1] - 0.2) < 1e-9 and STEPS[-1] < POLE and STEPS[-1] > 0.45

ALT = ("Two panels over the interval from 0 to 1. (a) A curve that falls a little, from 0.125 to 0.09. Seven dots at "
       "equal distances stand on the axis. (b) A curve that rises to infinity at a dotted vertical line near 0.49 "
       "and comes down on the other side. The dots on the axis start at 0, 0.2 and get closer and closer before "
       "the dotted line.")


@figure("n11-esc-continuity", size=(FULL * 0.9, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def draw(one, two):
    one.axes(0, 1, 0, 0.2, xlabel="t", ylabel=r"\lVert L_t^{-1} \rVert", xticks=[0, 0.5, 1], yticks=[0.1, 0.2], over=0.03)
    one.path([(i / 40, first(i / 40)) for i in range(41)], color="accent", width=1.3)
    for i in range(7):
        one.point((i / 6, 0), color="ink", r=1.7)
    two.axes(0, 1, 0, 2.2, xlabel="t", ylabel=r"\lVert L_t^{-1} \rVert", xticks=[0, 1], yticks=[1, 2], over=0.05)
    two.segment((POLE, 0), (POLE, 2), color="muted", width=0.7, dash="dotted")
    for side in (0, 1):
        ts = [POLE * i / 150 if side == 0 else POLE + (1 - POLE) * i / 150 for i in range(151)]
        two.path([(t, second(t)) for t in ts if abs(t - POLE) > 1e-6 and second(t) <= 2], color="accent", width=1.3)
    for t in STEPS:
        two.point((t, 0), color="ink", r=1.4)
