"""C23, Chapter 4, fig:sirm-endemic. The endemic model eq:sirm-endemic with the invented numbers gamma = 1,
mu = 0.05, beta = 4.2, so R0 = 4, from S = 0.6, I = 0.01, solved by the classical Runge-Kutta method.

The program checks S* = 0.25, I* = 0.0357, the period 2 pi/omega = 16.36 of prop:sirm-period, that the solution stays
in the triangle D, that V of thm:sirm-endemic does not increase along it, and that it ends near (S*, I*).
"""

import math

from mhb.figlib import FULL, figure

GAMMA, MU, BETA = 1.0, 0.05, 4.2
R0 = BETA / (GAMMA + MU)
SS, IS = 1 / R0, MU * (R0 - 1) / BETA
OMEGA = math.sqrt(MU * (GAMMA + MU) * (R0 - 1) - MU ** 2 * R0 ** 2 / 4)
assert abs(R0 - 4) < 1e-12 and abs(SS - 0.25) < 1e-12 and abs(IS - 0.0357) < 5e-5
assert abs(2 * math.pi / OMEGA - 16.36) < 5e-3
H, TMAX = 0.01, 80.0
N = int(round(TMAX / H))


def field(s, i):
    return MU - BETA * s * i - MU * s, BETA * s * i - (GAMMA + MU) * i


def lyap(s, i):
    return s - SS * math.log(s) + i - IS * math.log(i)


S, I = [0.6], [0.01]
for _ in range(N):
    s, i = S[-1], I[-1]
    a1, b1 = field(s, i)
    a2, b2 = field(s + H / 2 * a1, i + H / 2 * b1)
    a3, b3 = field(s + H / 2 * a2, i + H / 2 * b2)
    a4, b4 = field(s + H * a3, i + H * b3)
    S.append(s + H / 6 * (a1 + 2 * a2 + 2 * a3 + a4))
    I.append(i + H / 6 * (b1 + 2 * b2 + 2 * b3 + b4))
assert all(s > 0 and i > 0 and s + i <= 1 for s, i in zip(S, I))
VS = [lyap(s, i) for s, i in zip(S, I)]
assert all(VS[k + 1] <= VS[k] + 1e-12 for k in range(N))
assert abs(S[-1] - SS) < 2e-3 and abs(I[-1] - IS) < 2e-4, (S[-1], I[-1])
IMAX = max(I)
assert IMAX < 0.3, IMAX

ALT = ("Two panels. Left: time t from 0 to 80 across and I up. I rises from 0.01 to a first peak near 0.17, falls "
       "to 0.015, and then swings around the dashed level 0.036 with shrinking peaks about 16 time units apart. "
       "Right: S across from 0 to 0.7 and I up. The orbit starts at (0.6, 0.01), makes a large loop and spirals "
       "into the point (0.25, 0.036).")


@figure("c23-sirm-endemic", size=(FULL, 2.2), panels=2, aspect="auto", alt=ALT)
def endemic(left, right):
    top = 1.15 * IMAX
    left.axes(0, 83, 0, top, xlabel="t", ylabel="I", xticks=[20, 40, 60, 80], yticks=[0.1, 0.2], over=0.1)
    left.segment((0, IS), (80, IS), color="muted", dash="dashed")
    left.curve([(k * H, I[k]) for k in range(0, N + 1, 10)], color="series1")
    right.axes(0, 0.72, 0, top, xlabel="S", ylabel="I", xticks=[0.25, 0.5], yticks=[0.1, 0.2], over=0.1)
    right.curve([(S[k], I[k]) for k in range(0, N + 1, 10)], color="series1")
    right.point((SS, IS), r=1.1, color="series2")
