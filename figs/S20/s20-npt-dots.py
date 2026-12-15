"""S20, Chapter 1, fig:npt-dots (02-npt-formulas.md).

The graph of the sequence a_n = n^2 - 6n + 10 for n = 1 to 7 is seven points. The parabola y = x^2 - 6x + 10 is
drawn dashed in grey: it passes through the points, but only the points belong to the sequence.
"""
from mhb.figlib import FULL, figure


def a(n):
    return n * n - 6 * n + 10


pts = [(n, a(n)) for n in range(1, 8)]
assert [p[1] for p in pts] == [5, 2, 1, 2, 5, 10, 17]


@figure("s20-npt-dots", size=(FULL * 0.6, 2.6), aspect="auto", alt="Axes with n from 0 to 8 across and values from 0 to 18 up. Seven dots at (1, 5), (2, 2), (3, 1), (4, 2), (5, 5), (6, 10) and (7, 17). A grey dashed parabola goes through all the dots.")
def dots(c):
    c.axes(0, 7.8, 0, 18, xlabel="n", ylabel="a_n", xticks=list(range(1, 8)), yticks=[5, 10, 15])
    c.function(lambda x: x * x - 6 * x + 10, 0.6, 7.15, color="muted", dash="dashed")
    c.points(pts, color="accent", r=2.4)
    c.label((6.2, 15.5), "y = x^2 - 6x + 10", pos="left", color="muted", size="footnotesize")
