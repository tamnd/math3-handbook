"""P3, Chapter 6, fig:chf-not-continuous. Characteristic functions with a limit that is not continuous at 0.

Panel (a) draws the characteristic functions exp(-n t^2 / 2) of N(0, n) on [-2, 2] for n = 1, 10 and 100. They
tend to 1 at t = 0 and to 0 at each t != 0; the limit is drawn as a dot at (0, 1) and a dashed line at the height 0.
Panel (b) draws the densities of the same laws on [-15, 15], which flatten out: the mass escapes to infinity. The
program checks the values exp(-n t^2 / 2) at t = 0.3 against those of the Go example.
"""

import math

from mhb.figlib import FULL, figure

NS = (1, 10, 100)
assert [round(math.exp(-n * 0.09 / 2), 4) for n in NS] == [0.956, 0.6376, 0.0111]

ALT = ("Two panels. (a) Three bells over t from -2 to 2 with the top 1 at t = 0; they get narrower as n grows, and a "
       "dot at (0, 1) with a dashed line at 0 shows the limit. (b) Three bell-shaped densities over x from -15 to 15 "
       "that get lower and wider as n grows.")


@figure("p3-chf-not-continuous", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def notcont(a, b):
    a.axes(-2, 2, 0, 1.05, xlabel="t", ylabel="", xticks=[-1, 0, 1, 2], yticks=[0.5, 1], origin=(-2, 0), over=0.3)
    a.segment((-2, 0), (2, 0), color="series2", dash="dashed")
    for n, w in zip(NS, (0.5, 0.7, 0.9)):
        a.function(lambda t, n=n: math.exp(-n * t * t / 2), -2, 2, n=401, color="series1", width=w)
    a.point((0, 1), color="series2", r=2.0)
    a.caption = r"$e^{-nt^2/2}$, $n = 1, 10, 100$"
    b.axes(-15, 15, 0, 0.42, xlabel="x", ylabel="", xticks=[-10, -5, 0, 5, 10], yticks=[0.2, 0.4], origin=(-15, 0),
           over=1.0)
    for n, w in zip(NS, (0.5, 0.7, 0.9)):
        b.function(lambda x, n=n: math.exp(-x * x / (2 * n)) / math.sqrt(2 * math.pi * n), -15, 15, n=401,
                   color="series1", width=w)
    b.caption = r"the densities of $N(0, n)$"
