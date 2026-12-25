"""A7, Chapter 4, fig:pdec-zero-divisors. The classes of Z/12 on a circle, with the zero divisors marked.

Ass(Z/12) = {(2), (3)}, and the zero divisors on Z/12 are the union of these two primes. The program finds the a
with ab = 0 for some b != 0, and checks that they are the classes divisible by 2 or by 3, eight of them with 0
among them, and that the rest are the units 1, 5, 7, 11.
"""

import math

from mhb.figlib import WIDE, figure, tint

N = 12
ZD = {a for a in range(N) if any(a * b % N == 0 for b in range(1, N))}
TWO = {a for a in range(N) if a % 2 == 0}
THREE = {a for a in range(N) if a % 3 == 0}
UNITS = {a for a in range(N) if math.gcd(a, N) == 1}
assert ZD == TWO | THREE and len(ZD) == 8 and 0 in ZD
assert UNITS == {1, 5, 7, 11} == set(range(N)) - ZD

ALT = ("Twelve dots on a circle, labeled 0 to 11 clockwise from the top. The six even classes are filled dots, for "
       "the ideal (2). The classes 0, 3, 6 and 9 carry a ring, for the ideal (3), so 0 and 6 are both filled and "
       "ringed, while 3 and 9 are grey dots with a ring. The units 1, 5, 7 and 11 are hollow. A legend in the middle "
       "shows a filled dot for (2) and a ring for (3).")

COL = "accent"
R = 0.9


def spot(a, r=R):
    t = math.pi / 2 - 2 * math.pi * a / N
    return (r * math.cos(t), r * math.sin(t))


@figure("a7-pdec-zero-divisors", size=(WIDE * 0.6, 2.4), alt=ALT)
def zero_divisors(c):
    c.circle((0, 0), R, color="muted", width=0.4)
    for a in range(N):
        if a in THREE:
            c.circle(spot(a), 0.11, color="ink", width=0.7)
        c.point(spot(a), color=COL if a in TWO else "muted", hollow=a in UNITS, r=2.0)
        c.label(spot(a, R + 0.22), str(a), pos="center", size="footnotesize")
    c.point((-0.15, 0.15), color=COL, r=2.0)
    c.label((-0.05, 0.15), "(2)", pos="right", size="scriptsize")
    c.circle((-0.15, -0.15), 0.11, color="ink", width=0.7)
    c.label((-0.05, -0.15), "(3)", pos="right", size="scriptsize")
