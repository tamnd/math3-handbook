"""S17, Chapter 11, fig:rfn-moved (01-rfn-reciprocal.md).

y = (3x - 1)/(x - 2) = 3 + 5/(x - 2), centre (2, 3).
"""
from mhb.figlib import figure

f = lambda x: (3 * x - 1) / (x - 2)
for x in (-3, 0, 1, 3, 7):
    assert abs(f(x) - (3 + 5 / (x - 2))) < 1e-12


@figure("s17-rfn-moved", size=(3.4, 3.2), aspect="auto", alt="A hyperbola with its centre at (2, 3). The dotted lines x = 2 and y = 3 cross at the centre. One branch lies above and to the right of the centre, and the other below and to the left; the left branch crosses the y-axis at 1/2 and the x-axis at 1/3.")
def moved(a):
    a.axes(-5, 9, -6, 12, xticks=[-4, 2, 7], yticks=[3, 8], xticklabels=["-4", "", "7"], yticklabels=["", "8"])
    a.label((2, 0), "2", pos="below right", size="footnotesize", gap=2.6)
    a.label((0, 3), "3", pos="above left", size="footnotesize", gap=2.6)
    a.segment((2, -6), (2, 12), dash="dotted")
    a.segment((-5, 3), (9, 3), dash="dotted")
    a.function(f, -5, 1.9, n=400, ymax=12, color="accent")
    a.function(f, 2.1, 9, n=400, ymax=12, color="accent")
    a.point((2, 3), "(2, 3)", pos="below right", size="footnotesize", hollow=True)
    a.point((7, 4), "(7, 4)", pos="above", color="accent", size="footnotesize")
