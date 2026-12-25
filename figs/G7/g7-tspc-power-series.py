"""G7, Chapter 5, fig:tspc-power-series. The circle near (0, 1) and the first partial sums of the series of y.

The program computes the coefficients of the series T with T^2 = 1 - u^2 and T(0) = 1 with exact fractions.
"""

from fractions import Fraction

import numpy as np

from mhb.figlib import WIDE, figure, style

T = [Fraction(1)]
for n in range(1, 7):
    want = Fraction(-1) if n == 2 else Fraction(0)
    T.append((want - sum(T[i] * T[n - i] for i in range(1, n))) / 2)
assert T == [1, 0, Fraction(-1, 2), 0, Fraction(-1, 8), 0, Fraction(-1, 16)]

a = np.linspace(-0.12, np.pi + 0.12, 121)
u = np.linspace(-1.2, 1.2, 81)
part = lambda m: sum(float(T[i]) * u**i for i in range(m + 1))

ALT = ("The upper half of a circle and three arcs that touch it at the top point. The arcs of higher degree stay near the "
       "circle for longer and leave it only at the sides.")


@figure("g7-tspc-power-series", size=(WIDE * 0.62, 2.1), alt=ALT)
def power_series(c):
    c.view(-1.55, 1.65, -0.3, 1.25)
    for m, dash in ((2, "dotted"), (4, "dashed"), (6, "solid")):
        y = part(m)
        c.path(np.column_stack([u, y]), color="ink", width=0.7, dash=dash)
        c.label((u[-1], y[-1]), f"T_{m}", pos="right", size="footnotesize", gap=3)
    c.path(np.column_stack([np.cos(a), np.sin(a)]), color="accent", width=style.CURVE)
    c.point((0, 1), "p", pos="above", color="ink")
