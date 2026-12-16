"""C1, Chapter 11, fig:lmm-adams-errors. The error at t = 1 for y' = y cos t, y(0) = 1 (solution exp(sin t)) of the
Adams-Bashforth methods AB1 to AB4 and the Adams-Moulton methods AM1 to AM4, against the number of steps
n = 10, 20, ..., 320. The starting values come from the classical Runge-Kutta method, and the implicit equations
are solved by fixed point iteration. The program checks the measured orders between n = 80 and 160, and that AMp
is between 4 and 14 times more accurate than ABp for p = 2, 3, 4."""

import math

from _c1 import logaxes
from _lmm import ab, am, run, start
from _osm import fcos
from mhb.figlib import WIDE, figure

NS = [10, 20, 40, 80, 160, 320]
EX = math.exp(math.sin(1))


def err(m, n):
    h, k = 1 / n, len(m[0]) - 1
    return abs(run(m, fcos, 0, start(fcos, 0, [1.0], h, k), h, n)[n][0] - EX)


ERR = {(kind, p): [err(meth(p), n) for n in NS] for kind, meth in (("AB", ab), ("AM", am)) for p in range(1, 5)}
for (kind, p), e in ERR.items():
    assert abs(math.log2(e[3] / e[4]) - p) < 0.1, (kind, p)
for p in (2, 3, 4):
    r = ERR["AB", p][4] / ERR["AM", p][4]
    assert 4 < r < 14, (p, r)

ALT = ("A plot of the error at t = 1 against the number of steps n from 10 to 320, both on scales of powers of ten. "
       "Four pairs of falling lines, solid for Adams-Bashforth and dashed for Adams-Moulton, with slopes -1, -2, -3 "
       "and -4. Each dashed line lies below the solid line of the same order: for order 4 the errors at n = 320 are "
       "7 x 10^-11 and 6 x 10^-12, and for order 1 the two lines nearly coincide near 10^-3.")


@figure("c1-lmm-adams-errors", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def plot(c):
    logaxes(c, 1, 2.6, -12, -1, xlabel="n", ylabel="\\text{error}", xticks=[1, 2], yticks=[-12, -9, -6, -3],
            over=0.1)
    for p in range(1, 5):
        col = f"series{p}"
        for kind, dash in (("AB", None), ("AM", "dashed")):
            pts = [(math.log10(n), math.log10(e)) for n, e in zip(NS, ERR[kind, p])]
            c.polyline(pts, color=col, width=1.0, dash=dash)
            for q in pts:
                c.point(q, r=0.9, color=col)
        c.label((math.log10(NS[-1]), math.log10(ERR["AB", p][-1])), f"p = {p}", pos="right", size="footnotesize",
                color=col, gap=4)
