"""A10, Chapter 11, fig:tria-roof. Two equivalent roofs from X to Y.

The program checks the two equations for the integer roofs (2, 3) and (4, 6), which stand for the same fraction.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

(s, f), (t, g) = (2, 3), (4, 6)
a, b = 2, 1
assert s * a == t * b != 0 and f * a == g * b and Fraction(f, s) == Fraction(g, t)

ALT = ("The objects X on the left and Y on the right below, X' and X'' above them, and W at the top. Colored arrows s "
       "from X' and t from X'' go to X. Black arrows f from X' and g from X'' go to Y. Dashed arrows a and b go from "
       "W to X' and X''.")
AT = {"X": (-3.2, 0), "Y": (3.2, 0), "X'": (-1.5, 1.7), "X''": (1.5, 1.7), "W": (0, 2.9)}
ARROWS = (("X'", "X", "s", "above left", 0.5), ("X''", "Y", "g", "above right", 0.5),
          ("X''", "X", "t", "below", 0.72), ("X'", "Y", "f", "below", 0.72),
          ("W", "X'", "a", "above left", 0.5), ("W", "X''", "b", "above right", 0.5))


@figure("a10-tria-roof", size=(0.85 * FULL, 2.4), alt=ALT)
def roof(c):
    for p, q, name, side, at in ARROWS:
        (x0, y0), (x1, y1) = AT[p], AT[q]
        n = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
        k, m = 0.4 / n, 0.33 / n
        u, v = (x0 + k * (x1 - x0), y0 + k * (y1 - y0)), (x1 - m * (x1 - x0), y1 - m * (y1 - y0))
        color = "accent" if name in "st" else "ink"
        c.arrow(u, v, color=color, width=1.1 if name in "st" else 0.9, dash="dashed" if p == "W" else "solid")
        c.label((u[0] + at * (v[0] - u[0]), u[1] + at * (v[1] - u[1])), name, pos=side, color=color, gap=3.5)
    for name, p in AT.items():
        c.label(p, name, pos="center")
