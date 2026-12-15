"""S18, Chapter 8, fig:logl-bases (03-logl-change-base.md).

y = log_2 x, ln x, log x and log_{1/2} x for 0 < x <= 8, all through (1, 0). Stretch factors from log x:
1/log 2 = 3.32, 1/log e = 2.30, 1 and -3.32.
"""
import math

from mhb.figlib import FULL, figure

CURVES = [(2, r"\log_2 x", "series1"), (math.e, r"\ln x", "series2"), (10, r"\log x", "series3"),
          (0.5, r"\log_{1/2} x", "series4")]
assert round(1 / math.log10(2), 2) == 3.32 and round(1 / math.log10(math.e), 2) == 2.30
assert all(abs(math.log(1, b)) < 1e-12 for b, *_ in CURVES)
assert all(abs(math.log(x, 0.5) + math.log2(x)) < 1e-12 for x in (0.3, 5))


@figure("s18-logl-bases", size=(FULL * 0.85, 2.0), aspect="auto", alt="Four curves through the point (1, 0) for x from 0 to 8. Log base 2 of x rises fastest, then ln x, then log x, which is the flattest. Log base one half of x falls, as the mirror image of log base 2 of x in the x-axis.")
def fig(c):
    c.axes(0, 8.2, -3.6, 3.6, xlabel="x", ylabel="y", xticks=[1, 2, 4, 6, 8], yticks=[-3, -2, -1, 1, 2, 3])
    for b, name, col in CURVES:
        c.function(lambda x, b=b: math.log(x, b), 0.06, 8, ymax=3.5, color=col)
        c.label((8, math.log(8, b)), name, pos="right", color=col, size="footnotesize")
    c.point((1, 0))
