"""S18, Chapter 10, fig:hlf-two-counts (01-hlf-doubling-time.md).

The curve through (2, 500) and (8, 4500): b = 9^(1/6), a = 500 / b^2. Dashed levels at 1000, 2000 and 4000 meet the
curve at 2 + T, 2 + 2T, 2 + 3T with T = 6 / log2 9. Heights in thousands of cells.
"""
import math

from mhb.figlib import FULL, figure

B = 9 ** (1 / 6)
A = 500 / B ** 2
N = lambda t: A * B ** t / 1000
T = 6 / math.log2(9)
assert abs(N(8) - 4.5) < 1e-9 and round(T, 2) == 1.89
LEVELS = [(2 + k * T, 0.5 * 2 ** k) for k in range(1, 4)]
assert all(abs(N(t) - v) < 1e-9 for t, v in LEVELS)


@figure("s18-hlf-two-counts", size=(FULL * 0.8, 2.4), aspect="auto", alt="An increasing curve of the number of cells in thousands against the hours 0 to 9. Two large dots: 500 cells at 2 hours and 4500 cells at 8 hours. Dashed lines at 1000, 2000 and 4000 cells meet the curve at about 3.9, 5.8 and 7.7 hours.")
def fig(c):
    c.axes(0, 9, 0, 6.2, xlabel=r"\text{hours}", ylabel=r"\text{thousands}", xticks=list(range(1, 10)),
           yticks=[1, 2, 3, 4, 5, 6])
    c.function(N, 0, 9, color="series1")
    for t, v in LEVELS:
        c.segment((0, v), (t, v), color="muted", dash="dashed")
        c.segment((t, 0), (t, v), color="muted", dash="dashed")
        c.point((t, v), r=1.2)
    c.point((2, 0.5), color="series1", r=2.2)
    c.point((8, 4.5), color="series1", r=2.2)
    c.label((2, 0.5), "500", pos="above left", size="footnotesize", math=False)
    c.label((8, 4.5), "4500", pos="right", size="footnotesize", math=False)
    c.label((2 + T, 1), "2+T", pos="above left", size="scriptsize")
    c.label((2 + 2 * T, 2), "2+2T", pos="above left", size="scriptsize")
    c.label((2 + 3 * T, 4), "2+3T", pos="above left", size="scriptsize")
