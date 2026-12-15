"""S17, Chapter 1, fig:dom-secant (02-dom-notation.md).

The graph of y = x^2 and the line through (1, 1) and (3, 9): the run h = 2, the rise 8 and the slope 4 = 2x + h.
"""
from mhb.figlib import WIDE, figure

f = lambda x: x * x
x0, h = 1, 2
rise = f(x0 + h) - f(x0)
assert rise == 8 and rise / h == 2 * x0 + h == 4
line = lambda x: f(x0) + 4 * (x - x0)


@figure("s17-dom-secant", size=(WIDE, 2.4), aspect="auto", alt="An upward parabola y = x squared and a line through two of its points, (1, 1) and (3, 9). A horizontal segment of length 2 and a vertical segment of length 8 form a right triangle under the line.")
def secant(c):
    c.axes(-1.5, 4, -1, 11, xticks=[1, 2, 3], yticks=[2, 4, 6, 8, 10], grid=True)
    c.function(f, -1.3, 3.3, color="ink", ymax=11)
    c.function(line, 0.2, 3.4, color="accent")
    c.segment((1, 1), (3, 1), color="muted", dash="dashed")
    c.segment((3, 1), (3, 9), color="muted", dash="dashed")
    c.point((1, 1), "(1, 1)", pos="above left", color="ink")
    c.point((3, 9), "(3, 9)", pos="left", color="ink")
    c.label((2, 1), "h = 2", pos="below", size="footnotesize")
    c.label((3, 5), "8", pos="right", size="footnotesize")
