"""S17, Chapter 7, fig:pdiv-fraction-graphs (04-pdiv-fractions.md).

(a) y = (2x + 3)/(x + 1) = 2 + 1/(x + 1) comes close to the line y = 2. (b) y = (x^2 + 1)/(x - 1) =
x + 1 + 2/(x - 1) comes close to the line y = x + 1. The dashed lines are the quotients; the gap is the proper
fraction, which gets small when x is far from 0.
"""
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

f = lambda x: (2 * x + 3) / (x + 1)
g = lambda x: (x * x + 1) / (x - 1)
for x in (Fr(-7), Fr(-3, 2), Fr(1, 3), Fr(5), Fr(11)):
    assert f(x) == 2 + 1 / (x + 1) and g(x) == x + 1 + 2 / (x - 1)


@figure("s17-pdiv-fraction-graphs", size=(FULL, 2.8), panels=2, aspect="auto", share=False, alt="Two panels. On the left, the graph of 2x plus 3 over x plus 1 has two branches, one above and right of the point (minus 1, 2), one below and left of it; both come close to the dashed horizontal line y equals 2. On the right, the graph of x squared plus 1 over x minus 1 has two branches that come close to the dashed slanted line y equals x plus 1.")
def graphs(a, b):
    a.axes(-6, 6, -4, 8, xticks=[-4, -2, 2, 4], yticks=[-2, 2, 4, 6], grid=True)
    a.segment((-6, 2), (6, 2), color="muted", dash="dashed", width=0.6)
    a.segment((-1, -4), (-1, 8), color="muted", dash="dotted", width=0.5)
    a.function(f, -6, -1.05, ymax=8.2)
    a.function(f, -0.95, 6, ymax=8.2)
    a.label((4.5, 2), "y = 2", pos="below", size="footnotesize", color="muted")
    a.caption = "$\\dfrac{2x + 3}{x + 1} = 2 + \\dfrac{1}{x + 1}$"
    b.axes(-6, 6, -10, 12, xticks=[-4, -2, 2, 4], yticks=[-8, -4, 4, 8], grid=True)
    b.segment((-6, -5), (6, 7), color="muted", dash="dashed", width=0.6)
    b.segment((1, -10), (1, 12), color="muted", dash="dotted", width=0.5)
    b.function(g, -6, 0.95, ymax=12.2)
    b.function(g, 1.05, 6, ymax=12.2)
    b.label((-4.2, -3.2), "y = x + 1", pos="above left", size="footnotesize", color="muted")
    b.caption = "$\\dfrac{x^2 + 1}{x - 1} = x + 1 + \\dfrac{2}{x - 1}$"
