"""T8, Chapter 10, fig:dsun-cones. Two large solutions in one narrow cone, a plane picture of the proof for unit equations.

The program checks the two computations of the proof: the gap 5/3 for N = 0, and the intervals of Step 4 for N >= 3.
"""

import math
from fractions import Fraction as Fr

from mhb.figlib import figure

EPS = Fr(1, 100)


def big_f(n, lam):
    return 3 * n + 1 + lam * (1 + 3 * EPS) - 3 * min(2 * n + 1, lam)


assert all(big_f(0, Fr(k, 300)) < Fr(-1, 4) for k in range(300, 501))
for N in range(1, 200):
    lo, hi = Fr(5 * N + 7, 3), Fr(8 * N + 5, 3)
    for x in (lo, Fr(2 * N + 1), Fr(2 * N + 3), hi):
        if lo <= x <= hi:
            assert big_f(N, x) <= Fr(-(N + 1), 4) and big_f(N + 1, x) <= Fr(-(N + 2), 4)
    if N >= 3:
        assert Fr(5 * (N + 1) + 7, 3) <= hi
assert Fr(5 * 3 + 7, 3) == Fr(22, 3) < Fr(5, 3) ** 4

R, OUT, STEP = 1.0, 5.4, 11.25
ALT = ("A disk with the center 0 and the radius 4 log 256, and rays that cut the plane outside it into narrow cones. One cone is "
       "shaded. It holds two points P and P', with P' farther out and almost in the same direction.")


def pol(r, deg):
    return (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))


@figure("t8-dsun-cones", size=(4.7, 2.7), aspect="equal", alt=ALT)
def plot(c):
    c.view(-1.3, 5.7, -1.55, 2.5)
    lo, hi = 1 * STEP, 2 * STEP
    c.region([pol(R, lo), pol(OUT, lo), pol(OUT, hi), pol(R, hi)], color="series1", k=0.82)
    k = 0
    while k * STEP < 360:
        d = k * STEP
        far = R
        while far < OUT and -1.25 < pol(far + 0.02, d)[0] < 5.6 and -1.5 < pol(far + 0.02, d)[1] < 2.45:
            far += 0.02
        c.segment(pol(R, d), pol(far, d), color="muted", width=0.4)
        k += 1
    c.region([pol(R, 3 * j) for j in range(120)], color="muted", k=0.85, edge="ink", width=0.8)
    c.segment((0, 0), pol(R, 225), color="ink", width=0.6)
    c.label((0, 0.32), r"4\log256", pos="center", size="footnotesize")
    c.point((0, 0), color="ink", r=1.2)
    for r, deg, name, pos in ((1.9, 16, "P", "right"), (4.4, 19, "P'", "above")):
        c.segment((0, 0), pol(r, deg), color="series2", width=0.7, dash="dashed")
        c.point(pol(r, deg), name, pos=pos, color="series2", r=2.2, size="footnotesize")
    c.label((4.35, -0.44), r"h(P') = \Lambda\,h(P)", pos="center", size="footnotesize", halo=True)
