"""N10, Chapter 10, fig:chao-lorenz-map. The Lorenz map: each local maximum z_n of z(t) on a solution of the Lorenz
system against the next one, z_(n+1).

The program follows the solution from (1, 1, 1) by the classical Runge-Kutta method with step 0.005, drops t <= 20,
and over the next 600 units of time takes each local maximum of z, refined by the parabola through three steps.
The picture shows the first 400 of the 801 pairs. They lie on a thin curve shaped like a tent with its peak near z = 38.6: Lorenz's observation that the
next maximum is nearly a function of the last one, with slope steeper than 1 on both sides. The diagonal is dashed.
The program checks that there are at least 700 maxima, all between 30 and 47, that pairs whose first entries differ
by less than 0.05 have second entries within 1, and that straight lines fitted to the two sides have slopes above
1.2 and below -1.2.
"""

import numpy as np

from chaokit import rk4

from mhb.figlib import WIDE, figure, style

H = 0.005
v = [1.0, 1.0, 1.0]
for _ in range(4000):
    v = rk4(v, H)
MAXIMA, z2, z1 = [], None, None
for _ in range(120000):
    v = rk4(v, H)
    z = v[2]
    if z2 is not None and z2 < z1 > z:
        a, b = (z2 - 2 * z1 + z) / 2, (z - z2) / 2
        MAXIMA.append(z1 - b * b / (4 * a))
    z2, z1 = z1, z
PAIRS = list(zip(MAXIMA, MAXIMA[1:]))
assert len(MAXIMA) >= 700 and 30 < min(MAXIMA) and max(MAXIMA) < 47
TOP = max(PAIRS, key=lambda p: p[1])
S = sorted(PAIRS)
assert max(abs(q[1] - p[1]) for p, q in zip(S, S[1:]) if q[0] - p[0] < 0.05) < 1
LEFT = np.array([p for p in PAIRS if p[0] < TOP[0] - 0.5])
RIGHT = np.array([p for p in PAIRS if p[0] > TOP[0] + 0.5])
assert np.polyfit(LEFT[:, 0], LEFT[:, 1], 1)[0] > 1.2 and np.polyfit(RIGHT[:, 0], RIGHT[:, 1], 1)[0] < -1.2
Z0, Z1 = 30.0, 48.0

ALT = ("A scatter of points in a square from 30 to 48 on both axes, z n across and z n plus 1 up. The points lie on "
       "a thin curve shaped like a tent: rising steeply from the lower left to a peak near 38.6 across and 46 up, "
       "then falling steeply; the dashed diagonal crosses the falling side.")


@figure("n10-chao-lorenz-map", size=(WIDE * 0.62, 2.5), alt=ALT)
def lorenz_map(c):
    c.view(Z0 - 1.2, Z1 + 0.6, Z0 - 1.2, Z1 + 0.6)
    c.axes(Z0, Z1, Z0, Z1, xlabel="z_n", ylabel="z_{n+1}", xticks=[30, 35, 40, 45], yticks=[30, 35, 40, 45],
           origin=(Z0, Z0), zero="", over=0.5)
    c.segment((Z0, Z0), (Z1, Z1), color="muted", dash="dashed", width=style.CTRL)
    for p in PAIRS[:400]:
        c.point(p, color="accent", r=0.8)
