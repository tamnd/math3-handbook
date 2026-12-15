"""P1, Chapter 13, fig:darts. The area of a quarter disk by random points.

Panel (a): 1000 points uniform in the unit square, from numpy's default generator with the seed 13. The 799 points
inside the quarter disk x^2 + y^2 < 1 are drawn in the accent colour, the others in grey, so the estimate of pi is
4 * 799 / 1000 = 3.196. Panel (b): the running estimate 4 k_n / n for n = 10 to 1000, where k_n counts the points
inside among the first n, with the band pi +- 1.96 sqrt(pi (4 - pi) / n) of the central limit theorem from n = 20 and the dashed
line at pi. The program checks the count 799, the final estimate and that the estimate leaves the band for only 18
of the 991 values of n.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

RNG = np.random.default_rng(13)
P = RNG.random((1000, 2))
IN = (P ** 2).sum(axis=1) < 1
EST = 4 * np.cumsum(IN) / np.arange(1, 1001)
SD = math.sqrt(math.pi * (4 - math.pi))
OUT = sum(abs(EST[n - 1] - math.pi) > 1.96 * SD / math.sqrt(n) for n in range(10, 1001))
assert IN.sum() == 799 and abs(EST[-1] - 3.196) < 1e-12 and OUT == 18, (IN.sum(), EST[-1], OUT)

ALT = ("Two panels. (a) A unit square full of dots; the dots under a quarter circle are coloured, the others grey. "
       "(b) A jagged curve that starts far from a dashed line at pi and settles near it, inside a band that narrows "
       "as n grows.")


@figure("p1-darts", size=(FULL, 2.5), panels=2, share=False, aspect="auto", alt=ALT)
def darts(a, b):
    a.axes(0, 1, 0, 1, xlabel="x", ylabel="y", xticks=[1], yticks=[1], zero="", over=0.0)
    for (x, y), i in zip(P, IN):
        a.point((x, y), color="accent" if i else "muted", r=0.8)
    a.function(lambda x: math.sqrt(max(0.0, 1 - x * x)), 0, 1, color="ink", width=style.CTRL)
    a.caption = "1000 points, 799 inside"
    b.axes(0, 1000, 2.4, 3.9, xlabel="n", ylabel="", xticks=[500, 1000], yticks=[3, 3.5], origin=(0, 2.4), zero="",
           over=0.0)
    b.function(lambda n: math.pi + 1.96 * SD / math.sqrt(n), 20, 1000, color="muted", width=style.CONSTR)
    b.function(lambda n: math.pi - 1.96 * SD / math.sqrt(n), 20, 1000, color="muted", width=style.CONSTR)
    b.segment((0, math.pi), (1000, math.pi), color="ink", dash="dashed", width=style.CTRL)
    b.path([(n, float(EST[n - 1])) for n in range(10, 1001)], color="accent", width=style.VECTOR)
    b.caption = r"the estimate $4 k_n / n$"
