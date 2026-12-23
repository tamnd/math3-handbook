"""N16, Chapter 8, fig:kse-variational. The entropy of the Markov measures on the golden mean shift.

The measure for p has the rows (p, 1 - p) and (1, 0) and the entropy H(p, 1 - p)/(2 - p). The program asserts that the
largest value on a grid is log(phi) = 0.4812 and that it is at p = 1/phi = 0.6180.
"""

import math

from mhb.figlib import FULL, figure


def h(p):
    return -sum(t * math.log(t) for t in (p, 1 - p) if t > 0) / (2 - p)


PHI = (1 + math.sqrt(5)) / 2
TOP = math.log(PHI)
best = max(range(1, 10 ** 5), key=lambda k: h(k / 10 ** 5)) / 10 ** 5
assert abs(best - 1 / PHI) < 1e-4 and abs(h(1 / PHI) - TOP) < 1e-12 and abs(TOP - 0.4812) < 5e-5

ALT = ("A curve for p from 0 to 1. It is 0 at both ends and has its largest value 0.4812 at p = 0.618, on a level "
       "dashed line.")


@figure("n16-kse-variational", size=(FULL * 0.75, 2.3), aspect="auto", alt=ALT)
def variational(c):
    c.axes(0, 1.06, 0, 0.56, xlabel="p", ylabel="h", xticks=[0.2, 0.4, 0.618, 0.8, 1],
           xticklabels=["0.2", "0.4", "0.618", "0.8", "1"], yticks=[0.1, 0.2, 0.3, 0.4], over=0.0)
    c.segment((0, TOP), (1, TOP), color="muted", width=0.8, dash="dashed")
    c.segment((1 / PHI, 0), (1 / PHI, TOP), color="muted", width=0.8, dash="dashed")
    pts = [((1 - math.cos(math.pi * k / 160)) / 2, h((1 - math.cos(math.pi * k / 160)) / 2)) for k in range(161)]
    c.polyline(pts, color="accent", width=1.4)
    c.point((1 / PHI, TOP), color="accent", r=2.0)
    c.label((0.2, TOP), r"\log \varphi = 0.4812", pos="above", size="footnotesize")
