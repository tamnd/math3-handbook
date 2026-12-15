"""T1, Chapter 6, fig:sqs-opening. The lattice points on the circles x^2 + y^2 = n for n = 5, 25 and 65.

The circle of radius sqrt(n) passes through r_2(n) lattice points: 8 for n = 5, 12 for n = 25 and 16 for n = 65.
The counts agree with the formula r_2(n) = 4 (d_1(n) - d_3(n)) of the chapter, which the program checks.
"""

import math

from mhb.figlib import FULL, figure

NS = [5, 25, 65]


def reps(n):
    m = math.isqrt(n)
    return [(x, y) for x in range(-m, m + 1) for y in range(-m, m + 1) if x * x + y * y == n]


def r2_formula(n):
    return 4 * sum((1 if d % 4 == 1 else -1) for d in range(1, n + 1) if n % d == 0 and d % 2)


PTS = {n: reps(n) for n in NS}
assert [len(PTS[n]) for n in NS] == [8, 12, 16] == [r2_formula(n) for n in NS]

ALT = ("Three panels, each a circle centred at the origin on a square grid with the lattice points on it marked. "
       "The circle x squared plus y squared equals 5 passes through 8 points such as (2, 1); the circle for 25 "
       "through 12 points such as (5, 0), (4, 3) and (3, 4); the circle for 65 through 16 points such as (8, 1), "
       "(7, 4), (4, 7) and (1, 8).")


@figure("t1-sqs-opening", size=(FULL, 1.9), panels=3, share=False, alt=ALT)
def circles(a, b, c):
    for cv, n in zip((a, b, c), NS):
        m = math.isqrt(n) + 1
        cv.view(-m - 0.3, m + 0.3, -m - 0.3, m + 0.3)
        cv.grid(-m, m, -m, m, step=1.0)
        cv.segment((-m, 0), (m, 0), color="muted", width=0.5)
        cv.segment((0, -m), (0, m), color="muted", width=0.5)
        cv.circle((0, 0), math.sqrt(n), color="series1", width=1.0)
        for p in PTS[n]:
            cv.point(p, color="series2", r=1.6)
        cv.caption = rf"$x^2 + y^2 = {n}$: {len(PTS[n])} points"
