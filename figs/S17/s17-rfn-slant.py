"""S17, Chapter 11, fig:rfn-slant (04-rfn-slant.md).

(a) (x^2 + 1)/(x - 1) = x + 1 + 2/(x - 1). (b) x + 1/x.
"""
from mhb.figlib import FULL, figure

f = lambda x: (x * x + 1) / (x - 1)
g = lambda x: x + 1 / x
for x in (-3, 0, 2, 5):
    assert abs(f(x) - (x + 1 + 2 / (x - 1))) < 1e-12
assert g(1) == 2 and g(-1) == -2


@figure("s17-rfn-slant", size=(FULL, 2.9), panels=2, share=False, aspect="auto", alt="Left: a graph with two branches, the dotted vertical line x = 1 and the dotted slant line y = x + 1; the right branch lies above the slant line and the left branch below it. Right: the graph of x + 1/x with the dotted line y = x; the right branch has its lowest point at (1, 2) and the left branch its highest point at (-1, -2).")
def slant(a, b):
    a.axes(-5, 6, -8, 11, xticks=[-3, 1, 3], yticks=[-5, 5])
    a.segment((1, -8), (1, 11), dash="dotted")
    a.segment((-5, -4), (6, 7), dash="dotted")
    a.function(f, -5, 0.95, n=400, ymax=11, color="accent")
    a.function(f, 1.05, 6, n=400, ymax=11, color="accent")
    a.caption = "$y = (x^2 + 1)/(x - 1)$"
    b.axes(-5, 5, -6, 6, xticks=[-3, 1, 3], yticks=[-4, 4])
    b.segment((-5, -5), (5, 5), dash="dotted")
    b.function(g, -5, -0.15, n=400, ymax=6, color="accent")
    b.function(g, 0.15, 5, n=400, ymax=6, color="accent")
    b.point((1, 2), "(1, 2)", pos="above", color="accent", size="footnotesize")
    b.point((-1, -2), "(-1, -2)", pos="below", color="accent", size="footnotesize")
    b.caption = "$y = x + 1/x$"
