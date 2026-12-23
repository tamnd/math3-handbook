"""G13, Chapter 9, fig:lbd-transition. Two trivial pieces of a line bundle, and a section in both coordinates."""

from math import exp, sin, tanh

from mhb.figlib import FULL, figure

N = 80
UP = 3.9                                   # the upper piece is drawn this much higher
g = lambda x: exp(0.9 * tanh(0.45 * (x - 5)))
b = lambda x: 1.15 + 0.45 * sin(1.05 * (x - 3.4))
a = lambda x: g(x) * b(x)
H = 2.4
xs = lambda x0, x1: [x0 + (x1 - x0) * i / N for i in range(N + 1)]
assert all(0.2 < a(x) < H - 0.2 for x in xs(0, 6)) and all(0.2 < b(x) < H - 0.2 for x in xs(4, 10))
assert all(g(x) > 0 for x in xs(4, 6))

ALT = ("Below, a rectangle over the open set U_1 with a level line e_1 and a curve a. Above and to the right, a rectangle over U_2 with "
       "a level line e_2 and a curve b. Over the shaded overlap an arrow marked times g goes from the upper to the lower rectangle. "
       "There the lower rectangle has a second, dashed curve, the basis e_2 = g e_1.")


@figure("g13-lbd-transition", size=(FULL, 3.0), alt=ALT)
def transition(c):
    for x0, x1, y in ((0, 6, 0), (4, 10, UP)):
        c.region([(4, y), (6, y), (6, y + H), (4, y + H)], color="accent", k=0.85)
        c.polygon([(x0, y), (x1, y), (x1, y + H), (x0, y + H)], color="muted", width=0.7)
        c.segment((x0, y + 1), (x1, y + 1), color="ink", width=0.9)
    c.curve([(x, a(x)) for x in xs(0, 6)], color="accent", width=1.4)
    c.curve([(x, UP + b(x)) for x in xs(4, 10)], color="accent", width=1.4)
    c.curve([(x, g(x)) for x in xs(4, 6)], color="ink", width=0.9, dash="dashed")
    c.arrow((5, UP - 0.25), (5, H + 0.25))
    c.label((5, (UP + H) / 2), r"\cdot\, g", pos="right", size="small", gap=5)
    c.label((0, 1), "e_1", pos="left", size="small", gap=4)
    c.label((0, a(0)), "a", pos="left", size="small", gap=4, color="accent")
    c.label((10, UP + 1), "e_2", pos="right", size="small", gap=4)
    c.label((10, UP + b(10)), "b", pos="right", size="small", gap=4, color="accent")
    c.label((6, g(6)), "e_2 = g e_1", pos="right", size="small", gap=4)
    c.label((6, a(6)), "a = g b", pos="right", size="small", gap=4, color="accent")
    for x0, x1, y, name, end, pos in ((0, 6, -0.75, "U_1", 0, "left"), (4, 10, -1.25, "U_2", 10, "right")):
        c.segment((x0, y), (x1, y), color="ink", width=2.0)
        c.label((end, y), name, pos=pos, size="small", gap=4)
