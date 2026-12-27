"""P5, Chapter 12, fig:mbch-adder. Two senders, one receiver, and the sum of two bits.

The program counts the pairs of bits for each sum and checks the chances 1/4, 1/2, 1/4.
"""

from fractions import Fraction
from itertools import product

from mhb.figlib import FULL, figure, tint

PAIRS = {s: [(a, b) for a, b in product((0, 1), repeat=2) if a + b == s] for s in range(3)}
CHANCE = {s: Fraction(len(p), 4) for s, p in PAIRS.items()}
assert CHANCE == {0: Fraction(1, 4), 1: Fraction(1, 2), 2: Fraction(1, 4)}

ALT = ("Two boxes at the left, sender 1 above sender 2. Their arrows, with the bits X1 and X2, meet in a circle with a "
       "plus sign. An arrow with the sum Y goes from the circle to the box of the receiver. A table at the right has "
       "the sum 0 with the pair 00 and the chance 1/4, the sum 1 with the pairs 01 and 10 and the chance 1/2, and the "
       "sum 2 with the pair 11 and the chance 1/4. The row of the sum 1 is shaded.")


@figure("p5-mbch-adder", size=(FULL, 1.9), alt=ALT)
def adder(c):
    for y, words in ((1.15, "sender 1"), (-1.15, "sender 2")):
        c.rounded_rect(0, y - 0.38, 2.1, y + 0.38, 0.12, color="ink", width=0.9, fill="white")
        c.text((1.05, y), words, size="footnotesize")
    c.circle((4.2, 0), 0.32, color="ink", width=0.9, fill="white")
    c.label((4.2, 0), "+", pos="center")
    c.polyline([(2.1, 1.15), (4.2, 1.15), (4.2, 0.34)], color="ink", width=1.0, arrow="->")
    c.polyline([(2.1, -1.15), (4.2, -1.15), (4.2, -0.34)], color="ink", width=1.0, arrow="->")
    c.label((3.1, 1.15), "X_1", pos="above")
    c.label((3.1, -1.15), "X_2", pos="above")
    c.arrow((4.53, 0), (6.0, 0), color="ink", width=1.0)
    c.label((5.2, 0), "Y", pos="above")
    c.rounded_rect(6.0, -0.38, 7.9, 0.38, 0.12, color="ink", width=0.9, fill="white")
    c.text((6.95, 0), "receiver", size="footnotesize")
    rows = {0: 0.55, 1: -0.15, 2: -0.85}
    c.polygon([(8.7, -0.47), (13.1, -0.47), (13.1, 0.17), (8.7, 0.17)], fill=tint("accent", 0.8), color=None)
    c.segment((8.7, 0.93), (13.1, 0.93), color="ink", width=0.7)
    for x, y, words in ((9.1, 1.21, "sum"), (10.7, 1.25, "bits"), (12.4, 1.25, "chance")):
        c.text((x, y), words, size="footnotesize")
    for s, y in rows.items():
        c.label((9.1, y), str(s), pos="center", size="footnotesize")
        c.text((10.7, y), " or ".join(f"{a}{b}" for a, b in PAIRS[s]), size="footnotesize")
        c.label((12.4, y), rf"\tfrac{{{CHANCE[s].numerator}}}{{{CHANCE[s].denominator}}}", pos="center",
                size="footnotesize")
