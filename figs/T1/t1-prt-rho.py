"""T1, Chapter 11, fig:prt-rho. The rho shapes of x -> x^2 + 1 modulo the two prime factors of 8051 = 83 · 97.

From x_0 = 2 the sequence modulo 83 is 2, 5, 26, 13 and then the cycle 4, 17, 41, 22, 70 of length 5. Modulo 97 it
is 2 and then the cycle 5, 26, 95 of length 3. Floyd's method compares x_i and x_(2i) modulo 8051; at i = 3 they
agree modulo 97 and not modulo 83, so gcd(x_3 - x_6, 8051) = 97. The program computes the sequences and the step.
"""

import math
from math import gcd

from mhb.figlib import FULL, figure


def rho(p):
    seq, x = [], 2
    while x not in seq:
        seq.append(x)
        x = (x * x + 1) % p
    j = seq.index(x)
    return seq[:j], seq[j:]


T83, C83 = rho(83)
T97, C97 = rho(97)
assert (T83, C83) == ([2, 5, 26, 13], [4, 17, 41, 22, 70])
assert (T97, C97) == ([2], [5, 26, 95])
x = y = 2
for i in range(1, 10):
    x, y = (x * x + 1) % 8051, ((y * y + 1) ** 2 + 1) % 8051
    if gcd(x - y, 8051) > 1:
        break
assert i == 3 and gcd(x - y, 8051) == 97

ALT = ("Two shapes like the Greek letter rho. On the left, modulo 83, a tail 2, 5, 26, 13 rises to a loop 4, 17, "
       "41, 22, 70 of five points. On the right, modulo 97, a tail of the one point 2 leads to a loop 5, 26, 95 of "
       "three points.")


@figure("t1-prt-rho", size=(FULL * 0.85, 2.3), alt=ALT)
def plot(c):
    def shape(cx, tail, cyc, color, title):
        r = 0.28 * len(cyc) / math.pi + 0.15
        top = 0.25 * len(tail) + r
        center = (cx, top)
        cp = [(cx + r * math.sin(2 * math.pi * k / len(cyc)) * 1.0, top - r * math.cos(2 * math.pi * k / len(cyc)))
              for k in range(len(cyc))]
        tp = [(cx - 0.12 * (len(tail) - k), 0.25 * k - 0.0) for k in range(len(tail))]
        pts = tp + cp
        for a, b in zip(pts, pts[1:]):
            c.arrow(a, b, color="muted", width=0.45)
        c.arrow(cp[-1], cp[0], color="muted", width=0.45)
        for k, (p, v) in enumerate(zip(pts, tail + cyc)):
            inside = k >= len(tail)
            c.point(p, color=color if inside else "ink", r=1.3)
            if inside:
                ang = math.degrees(math.atan2(p[1] - center[1], p[0] - center[0]))
                c.label(p, str(v), pos=ang, size="scriptsize", math=False, color=color)
            else:
                c.label(p, str(v), pos="left", size="scriptsize", math=False)
        c.label((cx, -0.4), title, pos="center", size="footnotesize")
    shape(0, T83, C83, "series1", r"\text{mod } 83")
    shape(2.6, T97, C97, "series2", r"\text{mod } 97")
