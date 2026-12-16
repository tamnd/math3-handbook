"""S24, Chapter 9, fig:sec-secant (01-sec-average-rate.md).

The secant line of y = x^2 through P = (1, 1) and Q = (2, 4). The run is h = 1, the rise is f(2) - f(1) = 3, and the
secant y = 3x - 2 has the slope 3.
"""
from mhb.figlib import figure


def f(x):
    return x * x


A, H = 1.0, 1.0
M = (f(A + H) - f(A)) / H
assert M == 3 and all(abs(f(x) - (3 * x - 2)) < 1e-12 for x in (A, A + H))

ALT = ("The parabola y = x squared for x from -0.3 to 2.3. The points P = (1, 1) and Q = (2, 4) lie on it, and a "
       "line passes through both. A dashed horizontal run of length 1 goes from P to the right, and a dashed upright "
       "rise of length 3 goes up to Q. The line has the slope 3.")


@figure("s24-sec-secant", size=(3.2, 2.6), aspect="auto", alt=ALT)
def secant(c):
    c.axes(-0.4, 2.4, -0.4, 5.2, xticks=[1, 2], yticks=[1, 2, 3, 4, 5])
    c.function(f, -0.3, 2.25)
    c.segment((0.6, 3 * 0.6 - 2), (2.35, 3 * 2.35 - 2), color="ink", width=0.9)
    c.segment((1, 1), (2, 1), color="muted", dash="dashed")
    c.segment((2, 1), (2, 4), color="muted", dash="dashed")
    c.label((1.5, 1), "h = 1", pos="below", size="footnotesize", color="muted")
    c.label((2, 2.5), "3", pos="right", size="footnotesize", color="muted")
    c.point((1, 1), "P", pos="above left", color="ink")
    c.point((2, 4), "Q", pos="above left", color="ink")
    c.label((1.55, 2.4), "y = x^2", pos="below right", color="accent")
