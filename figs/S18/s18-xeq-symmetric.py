"""S18, Chapter 9, fig:xeq-symmetric (03-xeq-quadratic.md).

y = e^x + e^-x, lowest point (0, 2), meets y = 4 at x = +-ln(2 + sqrt 3) ~ +-1.317.
"""
import math

from mhb.figlib import FULL, figure

X = math.log(2 + math.sqrt(3))
assert abs(X - 1.317) < 1e-3 and abs(math.exp(X) + math.exp(-X) - 4) < 1e-12
assert abs(math.log(2 - math.sqrt(3)) + X) < 1e-12
XE = math.acosh(5.6 / 2)


@figure("s18-xeq-symmetric", size=(FULL * 0.65, 2.2), aspect="auto", alt="A U-shaped curve y = e to the x plus e to the minus x, symmetric about the y-axis, with its lowest point at (0, 2). The dashed line y = 4 meets it at x about -1.317 and x about 1.317.")
def symmetric(c):
    c.axes(-2.4, 2.4, 0, 6, xticks=[-2, -1, 1, 2], yticks=())
    c.function(lambda x: math.exp(x) + math.exp(-x), -XE, XE, n=301, color="accent")
    c.segment((-2.4, 4), (2.4, 4), color="muted", dash="dashed")
    c.point((-X, 4), color="ink", label="-1.317", pos="below left")
    c.point((X, 4), color="ink", label="1.317", pos="below right")
    c.point((0, 2), color="accent", hollow=True, label="(0, 2)", pos="below right")
    c.label((2.4, 4), "y = 4", pos="above left", color="muted", size="footnotesize")
    c.label((XE, 5.6), "e^x + e^{-x}", pos="right", color="accent")
