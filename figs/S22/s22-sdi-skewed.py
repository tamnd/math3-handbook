"""S22, Chapter 8, fig:sdi-skewed (05-sdi-clt.md).

An invented skewed population: the number of hours that the students of a school spend on sport in a week, with the
values 0 to 6 hours and the chances 0.30, 0.25, 0.15, 0.10, 0.08, 0.07 and 0.05. The exact distribution of the mean of
a random sample of n students, for n = 1, 4 and 16, with the normal curve of the same centre and SD over the third.
"""
import math
from fractions import Fraction as F

from mhb.figlib import FULL, figure
from s22_infer_draw import bars, convolve, npdf

POP = {0: F(30, 100), 1: F(25, 100), 2: F(15, 100), 3: F(10, 100), 4: F(8, 100), 5: F(7, 100), 6: F(5, 100)}
MU = sum(v * p for v, p in POP.items())
VAR = sum((v - MU) ** 2 * p for v, p in POP.items())
assert sum(POP.values()) == 1 and MU == F(182, 100)
SIG = math.sqrt(VAR)
assert abs(SIG - 1.8077) < 1e-4


def mean_dist(n):
    return {F(s, n): p for s, p in convolve(POP, n).items()}


@figure("s22-sdi-skewed", size=(FULL, 1.9), panels=3, share=True, aspect="auto", alt="Three bar charts on the same scale from 0 to 6 hours. (a) The population: the tallest bar at 0 and lower bars to the right, a shape skewed to the right. (b) The mean of 4 students: the bars are less skewed and centred near 1.82. (c) The mean of 16 students: a narrow, almost symmetric bell centred at 1.82, with a normal curve drawn over the bars that follows them closely.")
def skewed(a, b, c):
    for k, n in ((a, 1), (b, 4), (c, 16)):
        d = mean_dist(n)
        w = 1 / n
        k.axes(-0.5, 6.5, 0, 0.95, xticks=[0, 1, 2, 3, 4, 5, 6], yticks=(), xlabel=r"\bar{x}", ylabel="",
               origin=(-0.5, 0), zero="", over=0.3)
        bars(k, [(float(v), float(p) / w) for v, p in d.items()], w, edge="ink" if n < 5 else "muted",
             lw=0.4 if n < 5 else 0.15)
        k.segment((float(MU), 0), (float(MU), 0.9), color="muted", dash="dashed")
        if n == 16:
            k.function(lambda x: npdf(x, float(MU), SIG / 4), 0, 4, n=200, color="ink", width=0.9)
        k.caption = "population" if n == 1 else f"$n = {n}$"
