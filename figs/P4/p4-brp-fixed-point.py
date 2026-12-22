"""P4, Chapter 8, fig:brp-fixed-point. The iteration s = f(s) from 0 for Lotka's law, and its upper right corner."""

import numpy as np

from _brp import extinction, gf, lotka
from mhb.figlib import FULL, figure

LAW = lotka()
Q = extinction(lambda s: gf(LAW, s))
assert abs(Q - 0.8797) < 5e-5
IT = [0.0]
while Q - IT[-1] > 1e-3:
    IT.append(gf(LAW, IT[-1]))
assert all(gf(LAW, s) > s for s in np.linspace(0, Q - 1e-6, 500))
assert all(gf(LAW, s) < s for s in np.linspace(Q + 1e-6, 1 - 1e-6, 500))
LO = 0.75

ALT = ("Two panels with the convex curve of f and the diagonal. (a) On the unit square the curve starts at 0.498 on "
       "the vertical axis, crosses the diagonal at q = 0.8797 and meets it again at 1. Steps lead from 0 up between "
       "the two lines to the crossing. (b) The square from 0.75 to 1. The curve is a little above the diagonal before "
       "q and a little below it between q and 1, and the steps get shorter toward q.")


def stairs(p, lo):
    pts = [(IT[0], IT[0])]
    for s, t in zip(IT, IT[1:]):
        pts += [(s, t), (t, t)]
    pts = [(x, y) for x, y in pts if x >= lo and y >= lo]
    p.path(pts, color="series2", width=0.7)


@figure("p4-brp-fixed-point", size=(FULL, 2.7), panels=2, share=False, aspect="equal", alt=ALT)
def fixed_point(a, b):
    a.axes(0, 1, 0, 1, xlabel="s", ylabel="f(s)", xticks=[0.5, 1], yticks=[0.5, 1], over=0.08)
    b.axes(LO, 1, LO, 1, xlabel="s", ylabel="f(s)", xticks=[0.8, 0.9, 1], yticks=[0.8, 0.9, 1], over=0.02, zero="",
           origin=(LO, LO))
    for p, lo in ((a, 0.0), (b, LO)):
        p.path([(lo, lo), (1, 1)], color="muted", width=0.7)
        p.curve([(float(s), gf(LAW, s)) for s in np.linspace(lo, 1, 121)], color="series1", width=1.0)
        stairs(p, lo)
        p.helper((Q, lo), (Q, Q))
        p.point((Q, Q), r=1.6)
        p.label((Q, lo), "q", pos="below", size="footnotesize")
    a.caption = "steps from 0 to $q$"
    b.caption = "the corner enlarged"
