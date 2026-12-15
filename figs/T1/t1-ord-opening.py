"""T1, Chapter 2, fig:ord-opening. The powers of 2 modulo 11 on a clock.

The ten units 1, ..., 10 modulo 11 sit on a circle, 1 at the top and the numbers going clockwise. An arrow goes from
each power 2^k to the next one, 2^(k+1). The arrows visit 1, 2, 4, 8, 5, 10, 9, 7, 3, 6 and return to 1, a closed
path through all ten units, so 2 is a primitive root modulo 11. The program computes the powers and checks this.
"""

import math

from mhb.figlib import figure

P = 11
POW = [pow(2, k, P) for k in range(P - 1)]
assert POW == [1, 2, 4, 8, 5, 10, 9, 7, 3, 6] and sorted(POW) == list(range(1, P))


def at(a, r=1.0):
    t = math.radians(90 - 360 * (a - 1) / (P - 1))
    return (r * math.cos(t), r * math.sin(t))


ALT = ("A circle with ten dots labelled 1 to 10 clockwise, 1 at the top. Blue arrows go from 1 to 2, 2 to 4, 4 to 8, "
       "8 to 5, 5 to 10, 10 to 9, 9 to 7, 7 to 3, 3 to 6 and 6 back to 1, a closed path through all ten dots.")


@figure("t1-ord-opening", size=(2.6, 2.6), alt=ALT)
def clock(c):
    c.circle((0, 0), 1.0, color="light", width=0.5)
    for k in range(P - 1):
        a, b = POW[k], POW[(k + 1) % (P - 1)]
        p, q = at(a), at(b)
        d = math.dist(p, q)
        s = 0.08 / d
        c.arrow((p[0] + s * (q[0] - p[0]), p[1] + s * (q[1] - p[1])),
                (q[0] - s * (q[0] - p[0]), q[1] - s * (q[1] - p[1])), color="series1", width=0.8)
    for a in range(1, P):
        c.point(at(a), color="ink", r=1.8)
        c.label(at(a, 1.18), str(a), pos="center", size="footnotesize")
