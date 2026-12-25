"""T2, Chapter 9, fig:cyfd-opening. The five factors 2 + zeta^i of 33 = 2^5 + 1^5.

The program multiplies the five numbers and checks that the product is 33, that the real one is 3 and that the other
four have the product 11.
"""

import cmath
import math

from mhb.figlib import FULL, figure, tint

Z = [cmath.exp(2j * math.pi * i / 5) for i in range(5)]
FACTORS = [2 + z for z in Z]
assert abs(math.prod(FACTORS) - 33) < 1e-9 and abs(FACTORS[0] - 3) < 1e-12
assert abs(math.prod(FACTORS[1:]) - 11) < 1e-9 and all(abs(abs(f - 2) - 1) < 1e-12 for f in FACTORS)
NAMES = ["3", r"2 + \zeta", r"2 + \zeta^2", r"2 + \zeta^3", r"2 + \zeta^4"]
POS = ["above right", "above right", "above left", "below left", "below right"]

ALT = ("The complex plane with a circle of center 2 and radius 1. Five points stand on it at equal distances: 3 on the "
       "real axis, 2 + zeta and 2 + zeta^4 to the upper and lower right of the center, and 2 + zeta^2 and 2 + zeta^3 on "
       "the left side.")


@figure("t2-cyfd-opening", size=(FULL * 0.9, 2.5), alt=ALT)
def plot(c):
    c.segment((-0.35, 0), (3.75, 0), color="muted", width=0.5)
    c.segment((0, -1.1), (0, 1.1), color="muted", width=0.5)
    c.circle((2, 0), 1, color=tint("accent", 0.6), width=0.8)
    c.point((0, 0), "0", pos="below left", size="footnotesize", r=1.3)
    c.tick((1, 0))
    c.label((0.98, 0), "1", pos="below left", size="footnotesize")
    c.point((2, 0), "2", pos="below", size="footnotesize", r=1.3)
    for f, name, pos in zip(FACTORS, NAMES, POS):
        c.segment((2, 0), (f.real, f.imag), color="light", width=0.6)
        c.point((f.real, f.imag), name, pos=pos, color="accent", r=2.4)
