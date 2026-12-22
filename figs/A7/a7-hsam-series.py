"""A7, Chapter 9, fig:hsam-series. The Hilbert series (1 + t)/(1 - t)^2 of the cone, with its two readings.

The program expands the fraction to degree 11 and gets 2n + 1. It checks that the pole order 2 is one more than the
degree of 2n + 1, and that the numerator at t = 1 is 2, the leading coefficient times 1!.
"""

from mhb.figlib import WIDE, figure, tint

NUM, ORDER = [1, 1], 2
SERIES = NUM + [0] * 10
for _ in range(ORDER):
    for i in range(1, len(SERIES)):
        SERIES[i] += SERIES[i - 1]
assert SERIES == [2 * n + 1 for n in range(12)]
assert sum(NUM) == 2 and ORDER - 1 == 1

ALT = ("The equation 1 + 3t + 5t^2 + 7t^3 + ... = (1 + t)/(1 - t)^2 in large type. An arrow from the numerator leads to "
       "a box: value 2 at t = 1, leading coefficient 2. An arrow from the denominator leads to a box: pole of order 2, "
       "degree 1.")
COL = "accent"


@figure("a7-hsam-series", size=(WIDE * 0.9, 1.7), alt=ALT)
def series(c):
    c.label((-1.55, 0), r"1 + 3t + 5t^2 + 7t^3 + \cdots \;=", pos="center", size="normalsize")
    c.label((0.55, 0.2), "1 + t", pos="center", size="normalsize")
    c.segment((0.05, 0), (1.05, 0), color="ink", width=0.6)
    c.label((0.55, -0.22), "(1 - t)^2", pos="center", size="normalsize")
    for y, first, second in ((0.62, r"\text{value } 2 \text{ at } t = 1", "leading coefficient 2"), (-0.62, r"\text{pole of order } 2", "degree 1")):
        c.rounded_rect(1.85, y - 0.33, 4.05, y + 0.33, 0.1, color=tint(COL, 0.35), width=0.7)
        c.label((2.95, y + 0.14), first, pos="center", size="footnotesize")
        c.text((2.95, y - 0.14), second, pos="center", size="footnotesize", color=COL)
    c.arrow((1.05, 0.25), (1.8, 0.58), color=COL, width=0.7)
    c.arrow((1.15, -0.27), (1.8, -0.58), color=COL, width=0.7)
