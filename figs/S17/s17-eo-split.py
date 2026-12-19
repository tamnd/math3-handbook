"""S17, Chapter 3, fig:eo-split (04-eo-split.md).

f(x) = x^3 + x^2 - 2x + 1 (solid), E(x) = x^2 + 1 (dashed), O(x) = x^3 - 2x (dotted); at x = 2: 5 + 4 = 9.
"""
from mhb.figlib import WIDE, figure

f = lambda x: x ** 3 + x * x - 2 * x + 1
E = lambda x: x * x + 1
O = lambda x: x ** 3 - 2 * x
assert all(abs(f(x) - E(x) - O(x)) < 1e-12 for x in [-2, -0.5, 0, 1.3, 2])
assert E(2) == 5 and O(2) == 4 and f(2) == 9


@figure("s17-eo-split", size=(WIDE, 2.8), aspect="auto", alt="Three curves: a cubic, a parabola with its lowest point at (0, 1), and an S-shaped odd cubic through the origin. Above x = 2, the heights 5 and 4 of the parabola and the odd cubic add up to the height 9 of the first cubic.")
def split(a):
    a.axes(-2.3, 2.3, -4.5, 9.8, xticks=[-2, -1, 1, 2], yticks=[-4, -2, 2, 4, 6, 8])
    a.function(f, -2.3, 2.05, color="ink", ymax=9.8)
    a.function(E, -2.3, 2.3, color="accent", dash="dashed", ymax=9.8)
    a.function(O, -2.25, 2.25, color="accent", dash="dotted", ymax=9.8)
    a.segment((2, 0), (2, 9), color="muted", width=0.5)
    a.point((2, 9), "9", pos="left", color="ink", size="footnotesize")
    a.point((2, 5), "5", pos="above left", color="accent", size="footnotesize")
    a.point((2, 4), "4", pos="right", color="accent", size="footnotesize")
    a.label((-2.3, E(-2.3)), "E", pos="above right", size="footnotesize", color="accent")
    a.label((-2.25, O(-2.25)), "O", pos="right", size="footnotesize", color="accent")
    a.label((-1.9, f(-1.9)), "f", pos="left", size="footnotesize")
