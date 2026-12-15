"""S18, Chapter 8, fig:logl-sum (04-logl-pitfalls.md).

y = log(x + 2) and y = log x + log 2 = log(2x) for 0 < x <= 8. They meet only at x = 2, height log 4.
"""
import math

from mhb.figlib import FULL, figure

A = lambda x: math.log10(x + 2)
B = lambda x: math.log10(x) + math.log10(2)
assert abs(A(2) - B(2)) < 1e-12 and round(A(2), 3) == 0.602
assert A(1) > B(1) and A(5) < B(5)


@figure("s18-logl-sum", size=(FULL * 0.85, 1.8), aspect="auto", alt="Two increasing curves for x from 0 to 8. The curve y = log(x + 2) starts at about 0.3 and rises slowly. The curve y = log x + log 2 starts far below 0 and rises faster. They cross once, at x = 2, at the height about 0.6.")
def fig(c):
    c.axes(0, 8.2, -1, 1.4, xlabel="x", ylabel="y", xticks=[1, 2, 4, 6, 8], yticks=[-1, -0.5, 0.5, 1])
    c.function(A, 0, 8, color="series1")
    c.function(B, 0.05, 8, color="series2")
    c.point((2, A(2)), color="ink")
    c.segment((2, 0), (2, A(2)), color="muted", dash="dotted")
    c.label((8, A(8)), r"y = \log(x + 2)", pos="below left", color="series1", size="footnotesize")
    c.label((8, B(8)), r"y = \log x + \log 2", pos="above left", color="series2", size="footnotesize")
