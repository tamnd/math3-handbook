"""A7, Chapter 10, fig:dede-two-generators. The ideal Q = (3, 1 + sqrt(-5)) and the multiples of 3 inside it.

Filled points: a + b sqrt(-5) with a = b modulo 3. Ringed points: a and b both divisible by 3. The program checks that
3 Z[sqrt(-5)] has index 3 in Q, that 1 + sqrt(-5) lies in Q and not in 3 Z[sqrt(-5)], and that the two generate Q: each
point of Q in the window is a combination of a multiple of 3 and a multiple k (1 + sqrt(-5)) with 0 <= k < 3.
"""

import math

from mhb.figlib import WIDE, figure

S = math.sqrt(5)
A, B = range(-4, 6), range(-1, 4)
Q = {(a, b) for a in A for b in B if (a - b) % 3 == 0}
THREE = {(a, b) for a, b in Q if a % 3 == 0 and b % 3 == 0}
assert (1, 1) in Q and (1, 1) not in THREE and (3, 0) in THREE
assert all(any((a - k) % 3 == 0 and (b - k) % 3 == 0 for k in range(3)) for a, b in Q)
BLOCK = [(a, b) for a in range(9) for b in range(9)]     # a full period of both lattices
assert sum((a - b) % 3 == 0 for a, b in BLOCK) == 3 * sum(a % 3 == 0 and b % 3 == 0 for a, b in BLOCK)

ALT = ("Filled lattice points in five slanted rows. From the point 0 one arrow runs right to 3 and one runs up to "
       "1 + sqrt(-5). Six points have a ring: -3, 0 and 3 in the row through 0, and the points above them three "
       "rows higher. The point 1 + sqrt(-5) has no ring.")

COL = "accent"


@figure("a7-dede-two-generators", size=(WIDE * 0.78, 2.7), alt=ALT)
def two_generators(c):
    for a, b in Q:
        c.point((a, b * S), color=COL, r=2.0)
    for a, b in THREE:
        c.circle((a, b * S), 0.32, color=COL, width=0.8)
    c.arrow((0, 0), (3 - 0.1, 0), color="ink", width=1.0)
    c.arrow((0, 0), (1 - 0.04, S - 0.1), color="ink", width=1.0)
    c.label((0, 0), "0", pos="below left", size="footnotesize", gap=6)
    c.label((3, 0), "3", pos="below right", size="footnotesize", gap=6)
    c.label((1, S), r"1 + \sqrt{-5}", pos="right", size="footnotesize")
