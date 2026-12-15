"""S18, Chapter 9, fig:xeq-four-eight (01-xeq-same-base.md).

y = 4^(x+1) and y = 8^x meet only at (2, 64): 2^(2x+2) = 2^(3x) gives x = 2.
"""
from mhb.figlib import FULL, figure

assert 4 ** 3 == 8 ** 2 == 64
assert 4 ** (1 + 1) > 8 ** 1 and 4 ** (2.5 + 1) < 8 ** 2.5

YM = 110


@figure("s18-xeq-four-eight", size=(FULL * 0.65, 2.3), aspect="auto", alt="Two rising curves. The curve y = 4 to the x plus 1 is higher on the left; the curve y = 8 to the x is lower on the left and steeper. They cross at the point (2, 64), and to the right of it 8 to the x is higher.")
def four_eight(c):
    c.axes(-1, 2.9, 0, YM, xticks=[1, 2], yticks=[64])
    c.function(lambda x: 4 ** (x + 1), -1, 2.39, n=201, color="series1")
    c.function(lambda x: 8 ** x, -1, 2.26, n=201, color="series2")
    c.point((2, 64), color="ink", label="(2, 64)", pos="right")
    c.segment((2, 0), (2, 64), color="light", dash="dotted")
    c.label((1.0, 16), "4^{x+1}", pos="above left", color="series1")
    c.label((1.3, 15), "8^x", pos="below right", color="series2")
