"""D7, Chapter 10, fig:flga-opening. The four graphs on three vertices and the part of the pairs that are edges."""

from fractions import Fraction

from mhb.figlib import FULL, figure

from flagkit import graph

POS = {0: (0.0, 0.0), 1: (1.2, 0.0), 2: (0.6, 1.0)}
GRAPHS = [[], [(0, 1)], [(0, 2), (1, 2)], [(0, 1), (0, 2), (1, 2)]]
PART = [Fraction(len(g), 3) for g in GRAPHS]
assert PART == [0, Fraction(1, 3), Fraction(2, 3), 1]
TEXT = ["0", r"\tfrac13", r"\tfrac23", "1"]
ALT = ("Four graphs on three vertices in a row, with the names d0, d1, d2, d3 above them: no edge, one edge, a path with two "
       "edges, and a triangle. The numbers below them are 0, one third, two thirds and 1.")


@figure("d7-flga-opening", size=(FULL, 1.35), aspect="equal", alt=ALT)
def opening(c):
    for i, g in enumerate(GRAPHS):
        graph(c, (2.7 * i, 0), POS, g)
        c.label((2.7 * i + 0.6, 1.5), f"d_{i}", pos="center", size="footnotesize")
        c.label((2.7 * i + 0.6, -0.55), TEXT[i], pos="center", color="accent")
