"""P1, Chapter 1, fig:ps-cont-below. Increasing events and their union.

For a point uniform in [0, 1] the events A_n = [0, 1 - 1/(n + 1)] grow with n, and their union is A = [0, 1). Each
row is one event; the numbers on the right are the probabilities, the lengths n/(n + 1), which increase to
P(A) = 1. The program checks that the rows are nested and that the lengths are the given fractions.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

ROWS = 6
ENDS = [1 - Fraction(1, n + 1) for n in range(1, ROWS + 1)]
assert all(ENDS[k] < ENDS[k + 1] for k in range(ROWS - 1))
assert ENDS[0] == Fraction(1, 2) and ENDS[-1] == Fraction(6, 7)

ALT = ("Seven horizontal segments under a unit interval. The first six are A1 to A6, from 0 to 1/2, 2/3, 3/4, 4/5, "
       "5/6 and 6/7; each is longer than the one above it. The last, in the accent, is A from 0 to 1 with the end 1 "
       "left open.")

DY = 0.28
L = 4.0


@figure("p1-continuity-below", size=(FULL, 2.4), alt=ALT)
def below(c):
    for k, e in enumerate(ENDS):
        y = -k * DY
        c.segment((0, y), (L * float(e), y), color="ink", width=1.6)
        c.label((0, y), f"A_{k + 1}", pos="left", size="footnotesize", gap=4)
        c.label((L, y), rf"\tfrac{{{e.numerator}}}{{{e.denominator}}}", pos="right", size="footnotesize", gap=6)
        c.construction((L * float(e), y + 0.06), (L * float(e), y - 0.06))
    y = -ROWS * DY - 0.12
    c.label((0, y + DY / 2 + 0.06), r"\vdots", pos="center", size="footnotesize")
    c.segment((0, y), (L, y), color="accent", width=1.6)
    c.point((L, y), hollow=True, color="accent", r=1.8)
    c.label((0, y), "A", pos="left", color="accent", gap=4)
    c.label((L, y), "1", pos="right", color="accent", size="footnotesize", gap=6)
    c.number_line(0, 1 * L, step=L / 4, y=0.4, labels=False, over=0.1, arrows="")
    for k, s in enumerate(["0", r"\tfrac14", r"\tfrac12", r"\tfrac34", "1"]):
        c.label((k * L / 4, 0.4), s, pos="above", size="footnotesize", gap=3)
    c.label((L + 0.65, 0.4), r"\mathbb{P}", pos="center", size="footnotesize")
