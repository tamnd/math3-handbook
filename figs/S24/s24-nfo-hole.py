"""S24, Chapter 2, fig:nfo-hole (02-nfo-quotients.md).

y = (x^2 - 1)/(x - 1) is the line y = x + 1 with the point (1, 2) missing (open circle).
"""
from mhb.figlib import WIDE, figure

q = lambda x: (x * x - 1) / (x - 1)
assert all(abs(q(x) - (x + 1)) < 1e-9 for x in [-2, 0, 0.99, 1.001, 3])

ALT = ("Axes with x from minus 2 to 3 and y from minus 1 to 4. A straight line rises through (minus 1, 0) and "
       "(0, 1). At the point (1, 2) it has a small open circle: the point is missing from the graph.")


@figure("s24-nfo-hole", size=(WIDE * 0.7, 2.4), aspect="auto", alt=ALT)
def hole(c):
    c.axes(-2.3, 3.2, -1.3, 4.2, xticks=[-2, -1, 1, 2, 3], yticks=[-1, 1, 2, 3, 4])
    c.function(lambda x: x + 1, -2.3, 0.95)
    c.function(lambda x: x + 1, 1.05, 3.2)
    c.helper((1, 0), (1, 2))
    c.helper((0, 2), (1, 2))
    c.point((1, 2), "(1, 2)", pos="below right", hollow=True, r=2.4, color="accent", size="footnotesize")
    c.label((-1.2, 3.0), r"y = \frac{x^2 - 1}{x - 1}", pos="center", size="footnotesize")
