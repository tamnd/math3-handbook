"""N10, Chapter 1, fig:orb-opening. Orbits of the logistic map f(x) = mu x (1 - x) from x_0 = 0.2 for mu = 2.8, 3.3
and 3.9, drawn as the points (n, x_n) for n = 0, ..., 40.

The program checks that for mu = 2.8 the orbit tends to the fixed point 1 - 1/mu = 0.642857, that for mu = 3.3 the
even and odd terms tend to the two points ((mu + 1) -+ sqrt((mu + 1)(mu - 3))) / (2 mu) = 0.4794 and 0.8236 of the
2-cycle. It also checks that the orbit from 0.2 + 10^-10 stays within 10^-9 of the drawn one for mu = 2.8 and 3.3,
while for mu = 3.9 the two orbits are more than 0.3 apart at some n <= 40.
"""

import math

from n10kit import logistic, orbit

from mhb.figlib import FULL, figure, style

N = 40
MUS = [2.8, 3.3, 3.9]
ORB = {mu: orbit(logistic(mu), 0.2, N) for mu in MUS}
P = 1 - 1 / 2.8
assert abs(ORB[2.8][-1] - P) < 1e-4, ORB[2.8][-1]
r = math.sqrt(4.3 * 0.3)
Q = sorted([(4.3 - r) / 6.6, (4.3 + r) / 6.6])
assert abs(Q[0] - 0.4794) < 1e-4 and abs(Q[1] - 0.8236) < 1e-4
assert abs(ORB[3.3][-1] - Q[1]) < 1e-6 and abs(ORB[3.3][-2] - Q[0]) < 1e-6
GAP = {mu: max(abs(x - y) for x, y in zip(ORB[mu], orbit(logistic(mu), 0.2 + 1e-10, N))) for mu in MUS}
assert GAP[2.8] < 1e-9 and GAP[3.3] < 1e-9 and GAP[3.9] > 0.3, GAP

ALT = ("Three panels of dots joined by thin lines, the values of an orbit against the step n from 0 to 40, between 0 "
       "and 1. Left: the dots settle on one level near 0.64. Middle: after a few steps they alternate between two "
       "levels near 0.48 and 0.82. Right: they jump about between 0.1 and 1 with no visible pattern.")


@figure("n10-orb-opening", size=(FULL, 1.75), panels=3, share=False, aspect="auto", alt=ALT)
def opening(*cs):
    for c, mu in zip(cs, MUS):
        c.view(-3, N + 4, -0.12, 1.12)
        c.axes(0, N, 0, 1, xlabel="n", ylabel="x_n", xticks=[20, 40], yticks=[0.5, 1], over=0.1)
        pts = list(enumerate(ORB[mu]))
        c.path(pts, color="muted", width=style.CONSTR)
        for p in pts:
            c.point(p, color="accent", r=1.0)
        c.caption = f"$\\mu = {mu}$"
