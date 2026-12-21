"""C4, Chapter 9, fig:ipm-counts. The number of steps of Mehrotra's method against the number m of rows, for random
linear programs with m rows and 2m columns.

For each m in 10, 20, 50, 100, 200 and 400 the program draws 10 problems with _c4ipm.random_lp from the generator
splitmix64 seeded with m (as RandomLP in Go), runs _c4ipm.primal_dual to mu and the relative residuals below 10^-8,
and checks the mean counts 9.8, 11.7, 13.2, 14.2, 15.4 and 16.5 (TestCounts). The grey curve 9.8 sqrt(m/10) has the
shape of the sqrt(m) of the bound of the short-step method, scaled to agree at m = 10; it reaches 62 at m = 400."""

import math

from _c4ipm import Rand, primal_dual, random_lp
from mhb.figlib import WIDE, figure

MS = (10, 20, 50, 100, 200, 400)
MEAN = {}
for m in MS:
    r = Rand(m)
    MEAN[m] = sum(len(primal_dual(*random_lp(m, 2 * m, r), eps=1e-8)) - 1 for _ in range(10)) / 10
assert [MEAN[m] for m in MS] == [9.8, 11.7, 13.2, 14.2, 15.4, 16.5]
assert abs(9.8 * math.sqrt(40) - 62) < 0.1

ALT = ("A plot of the mean number of steps against m on a logarithmic axis from 10 to 400. The accent dots of "
       "Mehrotra's method rise slowly from 9.8 at m = 10 to 16.5 at m = 400. A grey curve proportional to the "
       "square root of m starts at the same height at m = 10 and climbs to 62 at m = 400.")


@figure("c4-ipm-counts", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def counts(c):
    x0, x1 = 1.0, math.log10(400)
    c.view(0.85, 2.75, -6, 70)
    c.axes(x0, x1, 0, 65, xlabel="m", ylabel="", origin=(x0, 0), zero="", over=0.08,
           xticks=[math.log10(m) for m in MS], xticklabels=[str(m) for m in MS], yticks=[10, 20, 30, 40, 50, 60])
    c.function(lambda u: 9.8 * math.sqrt(10**u / 10), x0, x1, color="muted", width=0.8)
    pts = [(math.log10(m), MEAN[m]) for m in MS]
    c.polyline(pts, color="accent", width=0.8)
    for p in pts:
        c.point(p, color="accent", r=1.5)
    c.label((1.95, 9.8 * math.sqrt(10**1.95 / 10)), r"9.8\sqrt{m/10}", pos="above left", color="muted", size="footnotesize")
    c.label(pts[-1], r"\text{Mehrotra}", pos="below", color="accent", size="footnotesize")
