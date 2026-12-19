"""S17, Chapter 8, fig:rft-agree (04-rft-identity.md).

y = x^3 and y = x agree at the three numbers -1, 0, 1, but they are different polynomials: x^3 - x has degree 3, and
three roots are allowed. Two polynomials of degree at most 3 that agree at four numbers are equal.
"""
from mhb.figlib import WIDE, figure

f = lambda x: x**3
g = lambda x: x
assert [t for t in range(-5, 6) if f(t) == g(t)] == [-1, 0, 1]


@figure("s17-rft-agree", size=(WIDE, 2.6), aspect="auto", alt="The graph of y equals x cubed and the line y equals x. They meet at the three marked points (minus 1, minus 1), (0, 0) and (1, 1), and nowhere else.")
def agree(c):
    c.axes(-1.7, 1.7, -2.5, 2.5, xticks=[-1, 1], yticks=[-2, -1, 1, 2], zero="", grid=True)
    c.label((0, 0), "0", pos="below right", size="footnotesize", gap=2.6)
    c.function(f, -1.36, 1.36, color="series1", ymax=2.5)
    c.function(g, -1.7, 1.7, color="series2", ymax=2.5)
    for t in (-1, 0, 1):
        c.point((t, t), color="ink", r=2.0)
    c.label((1.3, f(1.3)), "y = x^3", pos="right", size="footnotesize", color="series1")
    c.label((1.6, 1.6), "y = x", pos="below right", size="footnotesize", color="series2")
