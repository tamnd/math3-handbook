"""T8, Chapter 8, fig:drot-two-bounds. The two bounds for the index with n = 3, eps = 1, m = 259.

The program checks that 259 is the least m above 144 log 6, and computes the numbers with fractions.
"""

from fractions import Fraction as F
from math import log

from mhb.figlib import figure

N, EPS, M = 3, F(1), 259
ETA = EPS / 12
assert M - 1 < 144 * log(2 * N) < M
TOP = (F(1, 2) - ETA) * M
LOSS = M * (1 + ETA) ** 2 / (2 + EPS)
LOW = TOP - LOSS
UP = EPS / 40
assert (int(100 * TOP), int(100 * LOSS), int(100 * LOW), UP) == (10791, 10132, 659, F(1, 40))

ALT = ("Two horizontal scales. The upper one runs from 0 to m = 259, with the middle m/2 marked. A point at 107.9 is the index at "
       "(alpha, ..., alpha). An arrow of the length 101.3 goes back from it to a point at 6.59. The lower scale enlarges the part "
       "from 0 to 8. It has the lower bound 6.59 on the right and the upper bound 0.025 of Roth's lemma at the left end, almost at 0.")


@figure("t8-drot-two-bounds", size=(5.2, 2.3), aspect="auto", alt=ALT)
def plot(c):
    c.view(-10, 274, -62, 48)
    top, loss, low = float(TOP), float(LOSS), float(LOW)
    s = 259 / 8
    c.path([(0, 15), (259, 15)], color="ink", width=0.8)
    for x, tex in ((0, "0"), (129.5, "m/2"), (259, "m = 259")):
        c.path([(x, 13), (x, 17)], color="ink", width=0.8)
        c.label((x, 12), tex, pos="below", size="footnotesize")
    c.point((top, 15), color="series1", r=2)
    c.label((top + 4, 24), r"(\tfrac12 - \eta)m = 107.9", pos="right", color="series1", size="footnotesize")
    c.arrow((top, 24), (low, 24), color="muted", width=0.8)
    c.label(((top + low) / 2, 24), r"\text{loss } 101.3", pos="above", color="muted", size="footnotesize")
    c.point((low, 15), color="series1", r=2)
    c.path([(0, 3), (0, -30)], color="light", width=0.6, dash="dashed")
    c.path([(8, 15), (259, -30)], color="light", width=0.6, dash="dashed")
    c.path([(0, -30), (259, -30)], color="ink", width=0.8)
    for x in (0, 2, 4, 6, 8):
        c.path([(x * s, -32), (x * s, -28)], color="ink", width=0.8)
        c.label((x * s, -33), str(x), pos="below", size="footnotesize")
    c.point((low * s, -30), color="series1", r=2.2)
    c.label((low * s, -44), r"\mathrm{ind}\,P \geq m\gamma = 6.59", pos="below", color="series1", size="footnotesize")
    c.point((float(UP) * s, -30), color="series2", r=2.2)
    c.label((float(UP) * s + 2, -27), r"\mathrm{ind}\,P \leq \varepsilon/40", pos="above right", color="series2", size="footnotesize")
