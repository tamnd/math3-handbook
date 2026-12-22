"""A9, Chapter 11, fig:hwm-dominant-region. The dominant weights of A_2 in the fundamental chamber.

The program finds the dominant weights mu with lambda - mu in Q^+ for lambda = 2 omega_1 + 2 omega_2, in two ways: from
the coefficients of lambda - mu, and with the steps of alg:hwm-dominant. It checks that both give the five points shown.
"""

import math
from fractions import Fraction as F

from mhb.figlib import FULL, figure, tint

EPS = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in (30, 150, 270)]
ROOT = ((2, -1), (-1, 2))
TOP = (2, 2)
S = 0.82


def at(a, b):
    return tuple(S * (a * EPS[0][i] - b * EPS[2][i]) for i in (0, 1))


def below(mu):
    a, b = TOP[0] - mu[0], TOP[1] - mu[1]
    k = F(2 * a + b, 3), F(a + 2 * b, 3)
    return all(x >= 0 and x.denominator == 1 for x in k)


found = [TOP]
for p in found:
    for j in (0, 1):
        q = (p[0] - ROOT[j][0], p[1] - ROOT[j][1])
        if p[j] > 0 and q not in found:
            found.append(q)
DOMINANT = {(a, b) for a in range(5) for b in range(5)}
LOW = {p for p in DOMINANT if below(p)}
assert LOW == {p for p in found if min(p) >= 0} == {(2, 2), (3, 0), (0, 3), (1, 1), (0, 0)}
SHOWN = sorted(p for p in DOMINANT if sum(p) <= 4)
ALT = ("The fundamental chamber of A_2, a wedge of 60 degrees with the edges along omega_1 and omega_2. The dominant "
       "weights a omega_1 + b omega_2 with a + b at most 4 are points in it with the labels (a, b). Five points are "
       "filled: (2, 2), (3, 0), (0, 3), (1, 1) and (0, 0). They lie in a darker quadrilateral with the corners 0, 3 omega_1, "
       "2 omega_1 + 2 omega_2 and 3 omega_2.")


@figure("a9-hwm-dominant-region", size=(FULL, 3.6), alt=ALT)
def region(c):
    c.polygon([at(0, 0), at(4.6, 0), at(0, 4.6)], fill=tint("accent", 0.92), color=tint("accent", 0.92), width=0.3)
    # lambda - mu has coefficients >= 0: the edges go from lambda in the directions -alpha_1 and -alpha_2.
    c.polygon([at(0, 0), at(3, 0), at(2, 2), at(0, 3)], fill=tint("accent", 0.75), color="accent", width=0.6)
    for end in ((4.6, 0), (0, 4.6)):
        c.segment(at(0, 0), at(*end), color="accent", width=0.9)
    for a, b in SHOWN:
        low = (a, b) in LOW
        c.circle(at(a, b), 0.06, fill="ink" if low else "white", color="ink", width=0.8)
        c.label(at(a, b), f"({a}, {b})", pos="left" if a == 0 else "right" if a > b or (a, b) == TOP else "below", size="footnotesize", gap=7)
    c.label(at(4.6, 0), r"\omega_1", pos="right", size="small", gap=5, color="accent")
    c.label(at(0, 4.6), r"\omega_2", pos="right", size="small", gap=6, color="accent")
