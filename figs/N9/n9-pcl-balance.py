"""N9, Chapter 1, fig:pcl-balance. The balance of a quantity in a box from x to x + h.

The flux F(x) enters on the left, F(x + h) leaves on the right, and the source f adds inside. The arrow lengths are in
the proportion of the example F(x) = 1 and F(x + h) = 0.7; the program checks that the box then gains 0.3 + f h.
"""

from mhb.figlib import WIDE, figure

X, H = 2.0, 2.0
F_IN, F_OUT = 1.0, 0.7
assert abs((F_IN - F_OUT) - 0.3) < 1e-12

ALT = ("A box over the interval from x to x plus h. An arrow F of x enters through the left side, a shorter arrow F of "
       "x plus h leaves through the right side. Inside, u is the amount per volume and a small arrow f enters from "
       "the source.")


@figure("n9-pcl-balance", size=(WIDE * 0.9, 1.45), aspect="equal", alt=ALT)
def balance(c):
    c.view(-0.1, 6.0, -0.55, 1.75)
    c.region([(X, 0), (X + H, 0), (X + H, 1.3), (X, 1.3)], color="accent", edge="ink")
    c.path([(0.1, 0), (5.8, 0)], color="ink", width=0.5, arrow="->")
    c.arrow((X - 1.5 * F_IN, 0.65), (X, 0.65), color="accent", width=1.4)
    c.arrow((X + H, 0.65), (X + H + 1.5 * F_OUT, 0.65), color="accent", width=1.4)
    c.label((X - 0.75, 0.65), "F(x)", pos="above", gap=4)
    c.label((X + H + 0.62, 0.65), "F(x + h)", pos="above", gap=4)
    c.label((X + 0.55, 0.65), "u", pos="center")
    c.arrow((X + 1.35, 1.65), (X + 1.35, 0.85), color="ink")
    c.label((X + 1.35, 0.8), "f", pos="below", gap=2)
    c.label((X, 0), r"x\vphantom{h}", pos="below", gap=4)
    c.label((X + H, 0), "x + h", pos="below", gap=4)
