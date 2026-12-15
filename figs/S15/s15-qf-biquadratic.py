"""S15, Chapter 8, fig:qf-biquadratic (05-qf-reducible.md).

The graph of y = x^4 - 5x^2 + 4 = (x^2 - 1)(x^2 - 4) for |x| <= 2.4, with its four roots -2, -1, 1, 2 marked.
"""
from mhb.figlib import WIDE, figure

f = lambda x: x ** 4 - 5 * x ** 2 + 4
assert all(f(r) == 0 for r in (-2, -1, 1, 2))


@figure("s15-qf-biquadratic", size=(WIDE, 2.3), aspect="auto", alt="A W-shaped graph, symmetric about the y-axis. It comes down from the upper left, crosses the x-axis at -2, has a low point, rises through -1 to a high point at (0, 4), falls through 1 to a second low point, and rises through 2. The four crossings are marked.")
def biquadratic(c):
    c.axes(-2.8, 2.8, -3, 9.5, xticks=[-2, -1, 1, 2], yticks=[-2, 2, 4, 6, 8], grid=True)
    c.function(f, -2.45, 2.45, color="ink")
    for r in (-2, -1, 1, 2):
        c.point((r, 0), color="accent")
    c.label((-2.25, 8.0), "y = x^4 - 5x^2 + 4", pos="right", size="footnotesize")
