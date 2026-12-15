"""N2, Chapter 13, fig:green-hole.

The proof of prop:green-angle-field. A simple closed curve C around the origin, r(t) = 1.6 + 0.3 cos 3t + 0.15 sin 2t
in polar form, run counterclockwise, and the circle of radius 0.45 around the origin, run clockwise. The region
between them is shaded.

The method: the program checks that r(t) > 0.45 for all t, so that the circle lies inside C, and computes the line
integral of the angle field (-y, x)/(x^2 + y^2) over C and over the circle, both counterclockwise, by the midpoint
rule. Both are 2 pi.
"""

import math

import numpy as np

from mhb.figlib import figure

RHO = 0.45


def r(t):
    return 1.6 + 0.3 * math.cos(3 * t) + 0.15 * math.sin(2 * t)


def angle_integral(curve, n=20000):
    s = 0.0
    for k in range(n):
        t0, t1 = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n
        p0, p1 = curve(t0), curve(t1)
        x, y = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
        s += (-y * (p1[0] - p0[0]) + x * (p1[1] - p0[1])) / (x * x + y * y)
    return s


def big(t):
    return (r(t) * math.cos(t), r(t) * math.sin(t))


def small(t):
    return (RHO * math.cos(t), RHO * math.sin(t))


T = np.linspace(0, 2 * math.pi, 241)
assert min(r(t) for t in T) > RHO + 0.5
assert abs(angle_integral(big) - 2 * math.pi) < 1e-6
assert abs(angle_integral(small) - 2 * math.pi) < 1e-6
RING = [big(t) for t in T] + [small(t) for t in T[::-1]]
ALT = ("A closed curve C with three bulges, around the origin, with arrows running counterclockwise. Inside it, a "
       "small circle around the origin with arrows running clockwise. The region between the two curves is shaded, "
       "and the origin, inside the small circle, is a hollow dot.")


@figure("n2-green-hole", size=(2.6, 2.6), alt=ALT)
def hole(c):
    c.region(RING, color="accent", k=0.88)
    c.curve([big(t) for t in T], closed=True)
    c.circle((0, 0), RHO, color="accent", width=1.2)
    for t in (0.6, 2.7, 4.8):
        c.arrow(big(t - 0.03), big(t + 0.03), color="accent", width=1.2)
    for t in (1.2, 3.3, 5.4):
        c.arrow(small(t + 0.08), small(t - 0.08), color="accent", width=1.2)
    c.point((0, 0), "0", pos="below", hollow=True)
    c.label(big(1.5), "C", pos="above right")
    c.label((0.95, 0.15), r"\text{curl} = 0", pos="center", size="small")
