"""T2, Chapter 1, fig:nfld-rings. The ring Z[sqrt(-3)] inside the integers of Q(sqrt(-3)).

The integers are a + b w with w = (1 + sqrt(-3))/2. A point is in Z[sqrt(-3)] when b is even. The program checks the
traces and norms of all drawn points, and that the cell of Z[sqrt(-3)] has twice the area of the cell of 1 and w.
"""

import math

from mhb.figlib import WIDE, figure

R3 = math.sqrt(3)
XM, YM = 2.6, 1.9
PTS = []
for b in range(-4, 5):
    for a in range(-8, 9):
        x2, y2 = 2 * a + b, b          # the number (x2 + y2 sqrt(-3))/2
        assert (x2 * x2 + 3 * y2 * y2) % 4 == 0
        inside = x2 % 2 == 0 and y2 % 2 == 0
        assert inside == (b % 2 == 0)
        if abs(x2 / 2) <= XM and abs(y2 * R3 / 2) <= YM:
            PTS.append(((x2 / 2, y2 * R3 / 2), inside))
assert abs(1 * R3 - 2 * (R3 / 2)) < 1e-12   # areas of the cells (1, sqrt(-3)) and (1, w)

ALT = ("Rows of dots in the complex plane that form a triangular lattice. In every other row the dots are hollow: they "
       "are integers that are not in Z[sqrt(-3)]. A tinted rectangle has the corners 0, 1, 1 + sqrt(-3) and "
       "sqrt(-3), and a parallelogram has the corners 0, 1, 1 + omega and omega.")


@figure("t2-nfld-rings", size=(WIDE, 2.7), alt=ALT)
def plot(c):
    c.region([(0, 0), (1, 0), (1, R3), (0, R3)], color="muted")
    c.segment((-XM - 0.2, 0), (XM + 0.2, 0), color="muted", width=0.4)
    c.segment((0, -YM - 0.1), (0, YM + 0.2), color="muted", width=0.4)
    c.polygon([(0, 0), (1, 0), (1.5, R3 / 2), (0.5, R3 / 2)], color="accent", width=0.8)
    for p, inside in PTS:
        c.point(p, color="ink" if inside else "accent", hollow=not inside, r=1.9)
    c.label((0, 0), "0", pos="below left", size="footnotesize")
    c.label((1, 0), "1", pos="below", size="footnotesize")
    c.label((0.5, R3 / 2), r"\omega", pos="above", size="footnotesize")
    c.label((0, R3), r"\sqrt{-3}", pos="above left", size="footnotesize")
