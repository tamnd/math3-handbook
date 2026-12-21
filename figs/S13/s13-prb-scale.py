"""S13, Chapter 7, fig:prb-scale. Five events of one roll of a die on the probability line: A a 7, B a 6, C an even
number, D less than 6, E less than 7."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s13p import probline

DIE = range(1, 7)
EVENTS = {"A": lambda k: k == 7, "B": lambda k: k == 6, "C": lambda k: k % 2 == 0, "D": lambda k: k < 6,
          "E": lambda k: k < 7}


@figure("s13-prb-scale", size=(FULL, 1.1), alt="A line from 0 to 1 with five dots: A at 0, B at one sixth, C at one half, D at five sixths and E at 1. Under the line the words impossible, even chance and certain.")
def scale(c):
    p = {e: Fraction(sum(1 for k in DIE if f(k)), 6) for e, f in EVENTS.items()}
    assert p == {"A": 0, "B": Fraction(1, 6), "C": Fraction(1, 2), "D": Fraction(5, 6), "E": 1}
    n0 = len(c.items)
    probline(c, 0.3, 5.0, 0.0, marks=[(v, r"\text{" + e + "}", True) for e, v in p.items()])
    for it in c.items[n0:]:  # the letters clear the ticks above the line
        if it["kind"] == "label" and it["pos"] == "above":
            it["gap"] = 5.5
