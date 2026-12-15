"""N3, Chapter 9, fig:baire-thomae.

Thomae's function on [0, 1]: T(p/q) = 1/q for a fraction in lowest terms, and T(x) = 0 for irrational x. The
figure shows the points (p/q, 1/q) with q <= 30. Above the dashed line y = 1/8 lie only the points with q <= 8,
finitely many, so near each irrational point the values are below 1/8 on a small interval.

The method: the program lists the fractions with gcd(p, q) = 1, and counts the 19 points above the line: the
fractions with q <= 7 (the value 1/8 itself is not above it).
"""

import math

from mhb.figlib import FULL, figure, style

PTS = [(p / q, 1 / q) for q in range(1, 31) for p in range(0, q + 1) if math.gcd(p, q) == 1]
ABOVE = [pt for pt in PTS if pt[1] > 1 / 8]
assert len(ABOVE) == 2 + sum(sum(1 for p in range(1, q) if math.gcd(p, q) == 1) for q in range(2, 8)) == 19
ALT = ("Axes with x from 0 to 1 and y from 0 to 1. Dots at the points (p/q, 1/q): two dots at height 1 above 0 "
       "and 1, one at height 1/2 above 1/2, two at height 1/3, and more and more dots at lower heights, which "
       "crowd towards the x-axis. A dashed horizontal line at height 1/8 has only a few dots above it.")


@figure("n3-baire-thomae", size=(FULL * 0.6, 2.2), aspect="auto", alt=ALT)
def thomae(c):
    c.axes(0, 1.05, 0, 1.05, xlabel="x", ylabel="y", xticks=[0.5, 1], yticks=[0.125, 0.5, 1],
           yticklabels=["1/8", "1/2", "1"], over=0.12)
    c.segment((0, 1 / 8), (1.05, 1 / 8), color="muted", width=0.5, dash="dashed")
    for pt in PTS:
        c.point(pt, color="accent", r=0.9 if pt[1] > 1 / 8 else 0.6)
