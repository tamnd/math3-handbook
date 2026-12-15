"""S18, Chapter 9, fig:xeq-quadratic-exponent (01-xeq-same-base.md).

y = 2^(x^2 - 3x) and y = 1/4: x^2 - 3x = -2 at x = 1 and x = 2; lowest point at x = 3/2, height 2^(-9/4) ~ 0.21.
"""
from mhb.figlib import FULL, figure


def f(x):
    return 2 ** (x * x - 3 * x)


assert f(1) == f(2) == 0.25 and abs(f(1.5) - 0.21) < 0.005 and f(0) == f(3) == 1


@figure("s18-xeq-quadratic-exponent", size=(FULL * 0.65, 2.2), aspect="auto", alt="A U-shaped curve y = 2 to the power x squared minus 3x, with value 1 at x = 0 and x = 3 and its lowest point near 0.21 at x = 1.5. The dashed line y = 1/4 meets it at x = 1 and x = 2.")
def quadratic_exponent(c):
    c.axes(-0.4, 3.4, 0, 1.6, xticks=[1, 1.5, 2, 3], xticklabels=["1", r"\tfrac32", "2", "3"], yticks=[0.25, 1],
           yticklabels=[r"\tfrac14", "1"])
    c.function(f, -0.2, 3.2, n=301, color="accent")
    c.segment((-0.4, 0.25), (3.4, 0.25), color="muted", dash="dashed")
    c.points([(1, 0.25), (2, 0.25)], color="ink")
    c.point((1.5, f(1.5)), color="accent", hollow=True, label="0.21", pos="below")
    c.label((3.0, 1.0), r"y = 2^{x^2 - 3x}", pos="right", color="accent")
