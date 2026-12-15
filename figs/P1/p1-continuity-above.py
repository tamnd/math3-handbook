"""P1, Chapter 1, fig:ps-cont-above. Shrinking events and their intersection.

For a point uniform in [0, 1] the events A_n = [1/2 - 1/(2n), 1/2 + 1/(2n)] shrink as n grows, and their
intersection is the single point 1/2. The numbers on the right are the probabilities 1/n, which decrease to
P({1/2}) = 0. The program checks that the rows are nested and that each has length 1/n.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

ROWS = 6
IV = [(Fraction(1, 2) - Fraction(1, 2 * n), Fraction(1, 2) + Fraction(1, 2 * n)) for n in range(1, ROWS + 1)]
assert all(IV[k][0] < IV[k + 1][0] and IV[k + 1][1] < IV[k][1] for k in range(ROWS - 1))
assert all(b - a == Fraction(1, n) for n, (a, b) in enumerate(IV, 1))

ALT = ("Seven horizontal rows under a unit interval. The first six are A1 to A6, intervals centred at 1/2 of "
       "lengths 1, 1/2, 1/3, 1/4, 1/5 and 1/6. The last row, in the accent, is the single point 1/2.")

DY = 0.28
L = 4.0


@figure("p1-continuity-above", size=(FULL, 2.4), alt=ALT)
def above(c):
    for k, (a, b) in enumerate(IV):
        y = -k * DY
        c.segment((L * float(a), y), (L * float(b), y), color="ink", width=1.6)
        c.label((0, y), f"A_{k + 1}", pos="left", size="footnotesize", gap=4)
        n = k + 1
        lab = "1" if n == 1 else rf"\tfrac{{1}}{{{n}}}"
        c.label((L, y), lab, pos="right", size="footnotesize", gap=6)
    y = -ROWS * DY - 0.12
    c.label((L / 2, y + DY / 2 + 0.06), r"\vdots", pos="center", size="footnotesize")
    c.point((L / 2, y), color="accent", r=2.0)
    c.label((0, y), r"\{\tfrac12\}", pos="left", color="accent", gap=4, size="footnotesize")
    c.label((L, y), "0", pos="right", color="accent", size="footnotesize", gap=6)
    c.number_line(0, L, step=L / 4, y=0.4, labels=False, over=0.1, arrows="")
    for k, s in enumerate(["0", r"\tfrac14", r"\tfrac12", r"\tfrac34", "1"]):
        c.label((k * L / 4, 0.4), s, pos="above", size="footnotesize", gap=3)
    c.label((L + 0.65, 0.4), r"\mathbb{P}", pos="center", size="footnotesize")
