"""A7, Chapter 9, fig:hsam-samuel. The lengths of A/m^n for the local ring A of the node, as a staircase.

The layers m^i/m^(i+1) have the lengths of the degree i parts of k[x, y]/(y^2 - x^2). The monomials that y^2 does not
divide are a basis, so the layers are 1, 2, 2, ... The program adds them up and gets 2n - 1 for n >= 1 and 0 for n = 0.
"""

from mhb.figlib import WIDE, figure, tint

N = 6
LAYER = [sum(1 for b in range(i + 1) if b < 2) for i in range(N)]
LENGTH = [sum(LAYER[:n]) for n in range(N + 1)]
assert LENGTH == [0] + [2 * n - 1 for n in range(1, N + 1)]

ALT = ("A staircase from n = 0 to n = 6. The heights above 0, 1, 2, 3, 4, 5, 6 are 0, 1, 3, 5, 7, 9, 11. The first rise "
       "is marked 1 and each later rise is marked 2.")
COL = "accent"
SX, SY = 0.55, 0.21


@figure("a7-hsam-samuel", size=(WIDE * 0.7, 2.5), alt=ALT)
def samuel(c):
    c.arrow((0, 0), ((N + 1.3) * SX, 0), color="muted", width=0.5)
    c.arrow((0, 0), (0, 12.6 * SY), color="muted", width=0.5)
    for n in range(1, N + 1):
        x0, x1, y0, y1 = n * SX, (n + 1) * SX, LENGTH[n - 1] * SY, LENGTH[n] * SY
        c.region([(x0, 0), (x1, 0), (x1, y1), (x0, y1)], color=COL, k=0.82)
        c.segment((x0, y0), (x0, y1), color=COL, width=1.0)
        c.segment((x0, y1), (x1, y1), color=COL, width=1.0)
        c.label((x0, (y0 + y1) / 2), "+%d" % LAYER[n - 1], pos="right", size="scriptsize", gap=3)
        c.label((x0 + SX / 2, y1), str(LENGTH[n]), pos="above", size="footnotesize", gap=3)
    c.segment((0, 0), (SX, 0), color=COL, width=1.0)
    c.label((SX / 2, 0), "0", pos="above", size="footnotesize", gap=3)
    for n in range(N + 1):
        c.label(((n + 0.5) * SX, 0), str(n), pos="below", size="scriptsize")
    c.label(((N + 1.3) * SX, 0), "n", pos="right", size="footnotesize")
    c.label((0, 12.6 * SY), r"\ell(A/\mathfrak{m}^n)", pos="above", size="footnotesize")
