"""S13, Chapter 7, fig:prb-opening. A bag with 3 red, 2 blue and 1 green counter, and the probabilities of the
three colours on the line from 0 to 1."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s13p import bag, probline

COUNTERS = [(r"\text{R}", 0.55), (r"\text{R}", 0.55), (r"\text{R}", 0.55), (r"\text{B}", 0.8), (r"\text{B}", 0.8), (r"\text{G}", 1.0)]


@figure("s13-prb-opening", size=(FULL, 1.8), alt="Left: a bag with six counters, three marked R for red, two marked B for blue and one marked G for green. Right: a line from 0 to 1 with dots at one sixth for green, one third for blue and one half for red. Under the line the words impossible at 0, even chance at one half and certain at 1.")
def opening(c):
    n = bag(c, (0.8, 0.1), COUNTERS)
    assert n == 6
    share = lambda col: Fraction(sum(1 for name, _ in COUNTERS if name == r"\text{" + col + "}"), n)
    assert (share("G"), share("B"), share("R")) == (Fraction(1, 6), Fraction(1, 3), Fraction(1, 2))
    probline(c, 2.2, 5.1, 0.0, marks=[(share("G"), r"P(\text{G}) = \tfrac{1}{6}", True),
                                       (share("B"), r"P(\text{B}) = \tfrac{1}{3}", False),
                                       (share("R"), r"P(\text{R}) = \tfrac{1}{2}", True)])
