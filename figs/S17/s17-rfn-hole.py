"""S17, Chapter 11, fig:rfn-hole (02-rfn-vertical.md).

(x^2 - 1)/(x^2 - x - 2) = (x - 1)/(x - 2) = 1 + 1/(x - 2) for x != -1, 2. Hole at (-1, 2/3).
"""
from fractions import Fraction as F

from mhb.figlib import figure

g = lambda x: (x - 1) / (x - 2)
for x in (-3, 0, 1, 3, 5):
    x = F(x)
    assert (x * x - 1) / (x * x - x - 2) == g(x) == 1 + 1 / (x - 2)
assert g(F(-1)) == F(2, 3)


@figure("s17-rfn-hole", size=(3.4, 3.2), aspect="auto", alt="A hyperbola with the dotted vertical asymptote x = 2 and the horizontal asymptote y = 1. On the left branch there is an open circle at (-1, 2/3), the hole of the graph. The left branch crosses the x-axis at 1.")
def hole(a):
    a.axes(-5, 7, -5, 7, xticks=[1, 2, 5], yticks=[1, 4], xticklabels=["1", "", "5"])
    a.label((2, 0), "2", pos="below right", size="footnotesize", gap=2.6)
    a.segment((2, -5), (2, 7), dash="dotted")
    a.function(g, -5, 1.9, n=400, ymax=7, color="accent")
    a.function(g, 2.1, 7, n=400, ymax=7, color="accent")
    a.point((-1, 2 / 3), "(-1, \\tfrac23)", pos="above", color="accent", hollow=True, size="footnotesize")
