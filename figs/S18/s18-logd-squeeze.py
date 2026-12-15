"""S18, Chapter 7, fig:logd-squeeze (05-logd-estimate.md).

Fractions around log2 3 = 1.58496...: (a) 3/2 (3^2 > 2^3) and 8/5 (3^5 < 2^8) on [1.45, 1.65]; (b) a zoom on
[1.582, 1.587] with 19/12 (3^12 > 2^19) and 65/41 (3^41 < 2^65).
"""
import math
from fractions import Fraction as F

from mhb.figlib import FULL, figure

L = math.log2(3)
LOW = [(F(3, 2), r"\tfrac32"), (F(19, 12), r"\tfrac{19}{12}")]
HIGH = [(F(8, 5), r"\tfrac85"), (F(65, 41), r"\tfrac{65}{41}")]
for f, _ in LOW:
    assert 3 ** f.denominator > 2 ** f.numerator and f < L
for f, _ in HIGH:
    assert 3 ** f.denominator < 2 ** f.numerator and f > L


def line(c, a, b, marks, step, every):
    c.number_line(a, b, step=step, every=every, arrows="", over=0, size="scriptsize")
    for f, name, col in marks:
        c.tick((float(f), 0), length=7, color=col)
        if col == "ink":
            c.label((float(f), 0), name, pos="below", size="footnotesize", gap=14)
        else:
            c.label((float(f), 0), name, pos="above", color=col, size="footnotesize", gap=5)
    c.view(a - 0.02 * (b - a), b + 0.02 * (b - a), -0.8, 0.6)


@figure("s18-logd-squeeze", size=(FULL, 1.3), panels=2, share=False, aspect="auto", alt="Two number lines. Left, from 1.45 to 1.65: marks at 3/2 = 1.5, at log base 2 of 3 = 1.585 and at 8/5 = 1.6. Right, a zoom from 1.582 to 1.587: marks at 19/12 = 1.5833, at log base 2 of 3 = 1.58496 and at 65/41 = 1.58537.")
def fig(a, b):
    line(a, 1.45, 1.65, [(LOW[0][0], LOW[0][1], "series1"), (L, r"\log_2 3", "ink"),
                         (HIGH[0][0], HIGH[0][1], "series2")], 0.05, 1)
    a.caption = "the first two bounds"
    line(b, 1.582, 1.587, [(LOW[1][0], LOW[1][1], "series1"), (L, r"\log_2 3", "ink"),
                           (HIGH[1][0], HIGH[1][1], "series2")], 0.001, 1)
    b.caption = "a zoom: two better bounds"
