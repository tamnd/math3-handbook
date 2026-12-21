"""S17, Chapter 11, fig:rfn-bottom (05-rfn-sketch.md).

x^2/(x - 1) = x + 1 + 1/(x - 1); f(x) - 4 = (x - 2)^2/(x - 1). Bottom (2, 4), top (0, 0).
"""
from fractions import Fraction as F

from mhb.figlib import figure

f = lambda x: x * x / (x - 1)
for x in (-3, 0, 2, 3, 5):
    x = F(x)
    assert f(x) == x + 1 + 1 / (x - 1) and f(x) - 4 == (x - 2) ** 2 / (x - 1)


@figure("s17-rfn-bottom", size=(4.0, 3.2), aspect="auto", alt="The graph of x^2/(x - 1) with the dotted lines x = 1, y = x + 1 and y = 4. The left branch has its highest point at the origin, where it touches the x-axis. The right branch has its lowest point at (2, 4), where the dotted line y = 4 touches it.")
def bottom(a):
    a.axes(-4, 6, -8, 11, xticks=[-2, 1, 2, 4], yticks=[-5, 4], xticklabels=["-2", "", "2", "4"], yticklabels=["-5", ""], halo=True)
    a.label((1, 0), "1", pos="below right", size="footnotesize", gap=2.6)
    a.label((0, 4), "4", pos="left", size="footnotesize", gap=2.6, halo=True)
    a.segment((1, -8), (1, 11), dash="dotted")
    a.segment((-4, -3), (6, 7), dash="dotted")
    a.segment((-4, 4), (6, 4), dash="dotted")
    a.function(f, -4, 0.95, n=400, ymax=11, color="accent")
    a.function(f, 1.05, 6, n=400, ymax=11, color="accent")
    a.point((2, 4), "(2, 4)", pos="below left", color="accent", size="footnotesize")
    a.point((0, 0), color="accent")
