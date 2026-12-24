"""D7, Chapter 11, fig:glim-density. The density of a path with two edges in a step function, as a sum of eight bars.

The program computes the sum with fractions and compares it with the integral of the square of the degree.
"""

from fractions import Fraction as Q
from itertools import product

from mhb.figlib import FULL, figure, style

LENGTH = (Q(1, 3), Q(2, 3))
W = ((Q(1), Q(1, 2)), (Q(1, 2), Q(1, 2)))
BARS = [((a, c, b), LENGTH[a] * LENGTH[c] * LENGTH[b], W[a][c] * W[c][b]) for a, c, b in product((0, 1), repeat=3)]
TOTAL = sum(w * h for _, w, h in BARS)
DEGREE = [sum(LENGTH[j] * W[i][j] for j in (0, 1)) for i in (0, 1)]
assert TOTAL == Q(17, 54) == sum(LENGTH[i] * DEGREE[i] ** 2 for i in (0, 1)) and DEGREE == [Q(2, 3), Q(1, 2)]
assert sum(w for _, w, _ in BARS) == 1

ALT = ("Left: a square cut into four blocks. The small block at the upper left is black with the number 1, and the "
       "other three are gray with the number one half. Right: eight bars side by side over an interval of length 1. "
       "Their heights are 1, one half, one quarter, one quarter, one half, one quarter, one quarter, one quarter, and "
       "the last bar, for the choice 2, 2, 2, is the widest.")


@figure("d7-glim-density", size=(FULL, 2.2), panels=2, ratios=(1, 1.9), share=False, alt=ALT)
def draw(a, b):
    cut = float(LENGTH[0])
    a.region([(0, 1 - cut), (cut, 1 - cut), (cut, 1), (0, 1)], color="ink", k=0.0)
    a.region([(0, 0), (1, 0), (1, 1), (cut, 1), (cut, 1 - cut), (0, 1 - cut)], color="ink", k=0.7)
    a.path([(0, 0), (1, 0), (1, 1), (0, 1)], closed=True, width=style.AXIS)
    a.segment((cut, 0), (cut, 1), width=style.AXIS)
    a.segment((0, 1 - cut), (1, 1 - cut), width=style.AXIS)
    a.label((cut / 2, 1 - cut / 2), "1", pos="center", color="white")
    half = r"\frac{1}{2}"
    for p in (((1 + cut) / 2, 1 - cut / 2), (cut / 2, (1 - cut) / 2), ((1 + cut) / 2, (1 - cut) / 2)):
        a.label(p, half, pos="center")
    for t, s in ((0, "0"), (cut, r"\frac{1}{3}"), (1, "1")):
        a.label((t, 1), s, pos="above", size="footnotesize")
        a.label((0, 1 - t), s, pos="left", size="footnotesize")
    wide, x = 1.9, 0.0
    b.segment((0, 0), (wide, 0), width=style.AXIS)
    b.segment((0, 0), (0, 1.05), width=style.AXIS)
    for h in (0.25, 0.5, 1):
        b.helper((0, h), (wide, h))
    for h, s in ((0.25, r"\frac{1}{4}"), (0.5, r"\frac{1}{2}"), (1, "1")):
        b.label((0, h), s, pos="left", size="footnotesize")
    for (i, j, k), w, h in BARS:
        x1 = x + wide * float(w)
        b.polygon([(x, 0), (x1, 0), (x1, float(h)), (x, float(h))], fill="ink", color="white", width=style.AXIS)
        name = f"{i + 1}{j + 1}{k + 1}"
        if (i, j, k) == (0, 0, 0):
            b.label(((x + x1) / 2, 1), name, pos="above", size="scriptsize")
        else:
            b.label(((x + x1) / 2, float(h)), name, pos="above", size="scriptsize", halo=True)
        x = x1
    b.label((0, 0), "0", pos="below", size="footnotesize")
    b.label((wide, 0), "1", pos="below", size="footnotesize")
