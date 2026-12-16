"""S24, Chapter 8, fig:sql-kinds (01-sql-tables.md).

Four sequences as dots (n, a_n), n = 1, ..., 20. (a) a_n = (n + 1)/n falls towards 1. (b) a_n = 1 + (-1)^n/n jumps
around 1 and closes in on it. (c) a_n = (-1)^n jumps between -1 and 1 for ever. (d) a_n = sqrt(n) rises beyond every
bound, more and more slowly.
"""
import math

from mhb.figlib import WIDE, figure

N = range(1, 21)
SEQS = (lambda n: (n + 1) / n, lambda n: 1 + (-1) ** n / n, lambda n: (-1) ** n, lambda n: math.sqrt(n))
assert SEQS[0](1) == 2 and SEQS[1](1) == 0 and SEQS[1](2) == 1.5 and SEQS[3](16) == 4

ALT = ("Four panels of dots against n from 1 to 20. Panel a: dots falling from 2 towards a dashed line at 1. Panel b: "
       "dots alternately below and above a dashed line at 1, starting at 0 and 1.5, closing in on the line. Panel c: "
       "dots alternately at -1 and 1. Panel d: dots rising from 1 to about 4.5 along a flattening curve.")


@figure("s24-sql-kinds", size=(WIDE, 1.7), panels=4, aspect="auto", alt=ALT)
def kinds(a, b, c, d):
    specs = ((a, -0.2, 2.2, [1, 2], 1, r"$\frac{n+1}{n}$"), (b, -0.2, 2.2, [1, 2], 1, r"$1 + \frac{(-1)^n}{n}$"),
             (c, -1.3, 1.3, [-1, 1], None, r"$(-1)^n$"), (d, -0.2, 4.8, [2, 4], None, r"$\sqrt{n}$"))
    for (cv, y0, y1, yt, lim, cap), f in zip(specs, SEQS):
        cv.axes(0, 23, y0, y1, xlabel="n", ylabel="", xticks=[10], yticks=yt, over=0.4)
        if lim is not None:
            cv.segment((0, lim), (21, lim), color="muted", dash="dashed")
        for n in N:
            cv.point((n, f(n)), color="accent", r=1.4)
        cv.caption = cap
