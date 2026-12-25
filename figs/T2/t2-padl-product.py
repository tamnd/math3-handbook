"""T2, Chapter 11, fig:padl-product. The number 12/35 at the places 2, 3, 5, 7 and infinity on a logarithmic scale.

The program computes the absolute values and checks that their product is 1, so the bars to the right and to the left
have the same total length.
"""

import math
from fractions import Fraction as F

from mhb.figlib import FULL, figure, tint

X = F(12, 35)


def size(x, p):
    v, n, d = 0, x.numerator, x.denominator
    while n % p == 0:
        n, v = n // p, v + 1
    while d % p == 0:
        d, v = d // p, v - 1
    return F(1, p) ** v


PLACES = [("2", size(X, 2)), ("3", size(X, 3)), ("5", size(X, 5)), ("7", size(X, 7)), (r"\infty", X)]
assert [v for _, v in PLACES] == [F(1, 4), F(1, 3), 5, 7, F(12, 35)]
assert math.prod(v for _, v in PLACES) == 1
assert all(size(X, p) == 1 for p in (11, 13, 17, 19, 23))
LOGS = [math.log(v) for _, v in PLACES]
assert math.isclose(sum(t for t in LOGS if t > 0), -sum(t for t in LOGS if t < 0))

ALT = ("Five horizontal bars that start at a vertical line with the value 1. The bars for 2, 3 and infinity go to the "
       "left, to one fourth, one third and 12 over 35. The bars for 5 and 7 go to the right, to 5 and 7. The axis "
       "below is logarithmic.")


@figure("t2-padl-product", size=(FULL, 2.3), aspect="auto", alt=ALT)
def plot(c):
    c.view(-2.75, 2.65, -5.75, 0.25)
    for i, (name, v) in enumerate(PLACES):
        y, t = -i - 0.35, math.log(v)
        col = "series1" if t > 0 else "series2"
        c.polygon([(0, y - 0.28), (t, y - 0.28), (t, y + 0.28), (0, y + 0.28)], fill=tint(col, 0.65), color=col,
                  width=0.7)
        val = str(v) if v.denominator == 1 else rf"\tfrac{{{v.numerator}}}{{{v.denominator}}}"
        c.label((t, y), val, pos="right" if t > 0 else "left", size="footnotesize", gap=3)
        c.label((-2.25, y), rf"\lvert x \rvert_{{{name}}}", pos="center", size="footnotesize", color="muted")
    c.segment((0, -4.95), (0, 0.15), color="ink", width=0.8)
    c.segment((-1.85, -4.95), (2.3, -4.95), color="muted", width=0.5)
    for v in (F(1, 5), F(1, 2), F(1), F(2), F(5), F(10)):
        t = math.log(v)
        if t < 2.3:
            c.segment((t, -5.05), (t, -4.95), color="muted", width=0.5)
            val = str(v) if v.denominator == 1 else rf"\tfrac{{{v.numerator}}}{{{v.denominator}}}"
            c.label((t, -5.05), val, pos="below", size="scriptsize", color="muted")
