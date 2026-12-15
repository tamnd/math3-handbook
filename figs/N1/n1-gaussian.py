"""N1, Chapter 12, fig:tech-gaussian. The bell curve and its area.

y = exp(-x^2) on [-3, 3], with the region under it shaded, and the dashed curve exp(-x), which lies above it for
x >= 1. The program checks the area over [-3, 3] with Simpson's rule, the total sqrt(pi), and the comparison.
"""

import math

from mhb.figlib import WIDE, figure, style


def g(x):
    return math.exp(-x * x)


n = 2000
h = 6 / n
simpson = h / 3 * sum((1 if k in (0, n) else 4 if k % 2 else 2) * g(-3 + k * h) for k in range(n + 1))
assert abs(simpson - 1.77241) < 1e-5 and abs(math.sqrt(math.pi) - 1.77245) < 1e-5
assert math.sqrt(math.pi) - simpson < 1e-4
assert all(g(1 + i / 50) <= math.exp(-(1 + i / 50)) + 1e-15 for i in range(200))


@figure("n1-gaussian", size=(WIDE, 2.0), aspect="auto", alt="The bell curve y = e to the minus x squared from -3 to 3, symmetric about the y-axis with the top at height 1, and the region under it shaded. A dashed curve e to the minus x lies above the bell curve for x at least 1.")
def gaussian(c):
    c.axes(-3.4, 3.2, 0, 1.15, xlabel="x", ylabel="y", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[0.5, 1], origin=(-3.4, 0), zero="")
    xs = [-3 + 6 * i / 300 for i in range(301)]
    c.region([(-3, 0)] + [(x, g(x)) for x in xs] + [(3, 0)], k=0.7)
    c.function(g, -3.3, 3.2)
    c.function(lambda x: math.exp(-x), 0.4, 3.2, color="muted", dash="dashed")
    c.label((0.0, 0.35), r"\sqrt\pi", pos="center", size="footnotesize")
    c.label((-1.2, g(-1.2)), r"y = e^{-x^2}", pos="left", size="footnotesize")
    c.label((2.2, math.exp(-2.2)), r"y = e^{-x}", pos="above right", size="footnotesize")
