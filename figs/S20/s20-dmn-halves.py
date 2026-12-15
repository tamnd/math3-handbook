"""S20, Chapter 8, fig:dmn-halves (03-dmn-sums.md).

A strip from 0 to 1, drawn 8 long. The pieces 1/2, 1/4, 1/8, 1/16 lie one after the other, dark and light in turn,
and end at 15/16. A brace marks the gap of 1/16 to the end of the strip.
"""
from fractions import Fraction as F

from mhb.figlib import FULL, figure

L = 8.0
pieces = [F(1, 2 ** k) for k in range(1, 5)]
assert sum(pieces) == F(15, 16) and 1 - sum(pieces) == pieces[-1]
NAMES = [r"\frac12", r"\frac14", r"\frac18", r"\frac1{16}"]


@figure("s20-dmn-halves", size=(FULL * 0.9, 1.4), alt="A long strip from 0 to 1. Pieces of length one half, one quarter, one eighth and one sixteenth lie in it one after the other. They end at fifteen sixteenths, and a brace marks the empty gap of one sixteenth up to 1.")
def halves(c):
    c.region([(0, 0), (L, 0), (L, 0.5), (0, 0.5)], color="white", k=0.0, edge="ink")
    start = F(0)
    for i, p in enumerate(pieces):
        x0, x1 = float(start) * L, float(start + p) * L
        c.region([(x0, 0), (x1, 0), (x1, 0.5), (x0, 0.5)], color="accent", k=0.4 if i % 2 == 0 else 0.8,
                 edge="ink")
        c.label(((x0 + x1) / 2, 0.5), NAMES[i], pos="above", size="footnotesize")
        start += p
    c.label((0, 0.25), "0", pos="left", size="footnotesize")
    c.label((L, 0.25), "1", pos="right", size="footnotesize")
    c.brace((L, -0.1), (L * 15 / 16, -0.1), r"\frac1{16}", size="footnotesize")
