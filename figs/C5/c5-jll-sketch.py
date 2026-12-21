"""C5, Chapter 10, fig:jll-sketch. Sketched least squares with sign matrices. Left: the simulated tall problem,
n = 5000 rows of p = 10 standard normal numbers and y the sum of the row plus a standard normal noise (seed 13),
with 20 sketches (seed 14). Right: the 1599 red wines with the design matrix [1 X] and the quality y, with 20
sketches (seed 16). Each dot is the residual of the sketched solution over the least residual for one sketch and
one number m of rows; the line joins the middle values, the 11th of the 20 ratios in increasing order. The program
checks the ratios of the text and the least residual 25.815 of the wines."""

import math

import numpy as np

from _jll import Rng, lstsq, sketch_ratios, tall, wine
from mhb.figlib import FULL, figure

XT, YT = tall(Rng(13), 5000, 10)
MT = [20, 30, 40, 60, 80, 100, 150, 200, 300, 400, 600, 800]
r = Rng(14)
T = np.array([sketch_ratios(r, XT, YT, MT) for _ in range(20)])
XW, YW = wine()
MW = [25, 50, 100, 200, 400]
r = Rng(16)
W = np.array([sketch_ratios(r, XW, YW, MW) for _ in range(20)])
MIDT, MIDW = np.sort(T, 0)[10], np.sort(W, 0)[10]
at = MT.index
assert round(np.linalg.norm(XW @ lstsq(XW, YW) - YW), 3) == 25.815
assert T[:, at(100)].max() < 1.1 and round(T[:, at(100)].max(), 3) == 1.088
assert [round(MIDT[at(k)], 3) for k in (20, 100, 400)] == [1.449, 1.052, 1.013]
assert round(T[:, at(800)].max(), 3) == 1.013
assert [round(MIDW[k], 3) for k in (2, 3, 4)] == [1.059, 1.026, 1.013] and round(W[:, 3].max(), 3) == 1.052
assert T.min() >= 1 and W.min() >= 1 and max(T.max(), W.max()) < 1.8

ALT = ("Two panels of ratios against the number m of sketch rows on a logarithmic scale. Left, the simulated "
       "problem with m from 20 to 800: the dots spread from 1.1 to 1.8 at m = 20 and close in on 1 as m grows, "
       "and the middle line falls from 1.45 to 1.01. Right, the wines with m from 25 to 400: the same picture, "
       "with the middle line falling from about 1.37 to 1.01.")


def x(m):
    return math.log10(m)


@figure("c5-jll-sketch", size=(FULL, 2.3), panels=2, aspect="auto", alt=ALT)
def sketch(a, b):
    for c, ms, R, mid, ticks in ((a, MT, T, MIDT, (20, 50, 100, 200, 500)), (b, MW, W, MIDW, (25, 50, 100, 200, 400))):
        c.axes(x(15), x(1000), 0.98, 1.8, xlabel="m", ylabel="", xticks=[x(t) for t in ticks],
               xticklabels=[str(t) for t in ticks], yticks=[1, 1.2, 1.4, 1.6, 1.8], origin=(x(15), 0.98), zero="",
               over=0.03)
        for j, m in enumerate(ms):
            for v in R[:, j]:
                c.point((x(m), v), color="muted", r=0.8)
        c.path([(x(m), v) for m, v in zip(ms, mid)], color="accent", width=0.9)
        for m, v in zip(ms, mid):
            c.point((x(m), v), color="accent", r=1.3)
    a.caption = "simulated, $n = 5000$, $p = 10$"
    b.caption = "red wines, $n = 1599$, $p = 12$"
