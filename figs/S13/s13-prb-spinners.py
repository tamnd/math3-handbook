"""S13, Chapter 7, fig:prb-spinners. (a) A spinner with three parts of different sizes: red is half of the circle,
blue and green a quarter each. (b) The same spinner cut into four equal parts, two of them red: four equally likely
outcomes."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s13 import spinner

PARTS = [(Fraction(1, 2), r"\text{R}", 0.55), (Fraction(1, 4), r"\text{B}", 0.8), (Fraction(1, 4), r"\text{G}", 1.0)]
EQUAL = [(Fraction(1, 4), r"\text{R}", 0.55), (Fraction(1, 4), r"\text{R}", 0.55), (Fraction(1, 4), r"\text{B}", 0.8),
         (Fraction(1, 4), r"\text{G}", 1.0)]


@figure("s13-prb-spinners", size=(FULL, 1.9), alt="Two spinners. (a) A circle with three parts: R fills the left half, B and G fill a quarter each on the right. An arrow points from the centre. (b) The same circle cut by two lines into four equal quarters: R, R, B and G.")
def spinners(c):
    assert sum(p[0] for p in PARTS) == 1 and all(p[0] == Fraction(1, 4) for p in EQUAL)
    assert sum(p[0] for p in EQUAL if p[1] == r"\text{R}") == PARTS[0][0]
    spinner(c, (1.2, 0.0), 0.75, [(PARTS[1][0], PARTS[1][1], PARTS[1][2]), (PARTS[2][0], PARTS[2][1], PARTS[2][2]),
                                   (PARTS[0][0], PARTS[0][1], PARTS[0][2])], start=90, pointer=30)
    c.text((1.2, -0.95), "(a) three parts", pos="below", size="footnotesize")
    spinner(c, (4.1, 0.0), 0.75, [EQUAL[2], EQUAL[3], EQUAL[0], EQUAL[1]], start=90, pointer=30)
    c.text((4.1, -0.95), "(b) four equal parts", pos="below", size="footnotesize")
