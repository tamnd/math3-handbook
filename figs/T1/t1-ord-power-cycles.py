"""T1, Chapter 2, fig:ord-power-cycles. The powers of 3 and of 5 modulo 16.

The eight units modulo 16 sit on a circle in increasing order. The powers of 3 are 1, 3, 9, 11 (blue cycle) and the
powers of 5 are 1, 5, 9, 13 (orange cycle). Both cycles have length 4, while there are 8 units, so no unit is a
primitive root modulo 16. The units 1, 5, 9, 13 and their negatives 15, 11, 7, 3 make up all the units. The program
computes the powers and checks these facts.
"""

import math

from mhb.figlib import figure

N = 16
UNITS = [a for a in range(N) if a % 2 == 1]
P3 = [pow(3, k, N) for k in range(4)]
P5 = [pow(5, k, N) for k in range(4)]
assert P3 == [1, 3, 9, 11] and P5 == [1, 5, 9, 13] and pow(3, 4, N) == 1 and pow(5, 4, N) == 1
assert sorted(P5 + [N - x for x in P5]) == UNITS
assert max(next(k for k in range(1, 9) if pow(a, k, N) == 1) for a in UNITS) == 4


def at(a, r=1.0):
    i = UNITS.index(a)
    t = math.radians(90 - 360 * i / len(UNITS))
    return (r * math.cos(t), r * math.sin(t))


ALT = ("A circle with the eight odd numbers 1 to 15 clockwise, 1 at the top. Blue arrows run 1 to 3 to 9 to 11 and "
       "back to 1, the powers of 3. Orange arrows run 1 to 5 to 9 to 13 and back to 1, the powers of 5. Each cycle "
       "has four steps.")


def cycle(c, pw, color, bend):
    for k in range(4):
        p, q = at(pw[k], bend), at(pw[(k + 1) % 4], bend)
        d = math.dist(p, q)
        s = 0.09 / d
        c.arrow((p[0] + s * (q[0] - p[0]), p[1] + s * (q[1] - p[1])),
                (q[0] - s * (q[0] - p[0]), q[1] - s * (q[1] - p[1])), color=color, width=0.8)


@figure("t1-ord-power-cycles", size=(2.6, 2.6), alt=ALT)
def clock(c):
    c.circle((0, 0), 1.0, color="light", width=0.5)
    cycle(c, P3, "series1", 1.0)
    cycle(c, P5, "series2", 1.0)
    for a in UNITS:
        c.point(at(a), color="ink", r=1.8)
        c.label(at(a, 1.18), str(a), pos="center", size="footnotesize")
