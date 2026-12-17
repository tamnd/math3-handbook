"""N6, Chapter 3, fig:omeas-stieltjes. An increasing function with two jumps, and the measure it gives.

F is 0 for x < 0, and for x >= 0 it is S(x) + 0.3 [x >= 1] + 0.2 [x >= 2] with the smooth part
S(x) = (1 - cos(pi x / 3)) / 4 for 0 <= x <= 3 and S(x) = 1/2 for x > 3. So F is increasing and right continuous,
and F rises from 0 to 1. Left: the graph of F; at each jump the filled dot is the value F(x) and the hollow dot is
the limit from the left. Right: the Lebesgue-Stieltjes measure of F, as the density S'(x) = (pi / 12) sin(pi x / 3)
on [0, 3] plus the point masses 0.3 at 1 and 0.2 at 2, drawn as stems. For example
mu_F((0.5, 2]) = F(2) - F(0.5) = 0.875 - 0.0335 = 0.8415, which is 0.3415 from the density and 0.5 from the two
point masses.

The program checks these numbers, and that the integral of the density over [0, 3] is 1/2.
"""

import math

from mhb.figlib import FULL, figure


def S(x):
    if x <= 0:
        return 0.0
    if x >= 3:
        return 0.5
    return (1 - math.cos(math.pi * x / 3)) / 4


def F(x):
    if x < 0:
        return 0.0
    return S(x) + 0.3 * (x >= 1) + 0.2 * (x >= 2)


def dens(x):
    return math.pi / 12 * math.sin(math.pi * x / 3) if 0 <= x <= 3 else 0.0


M = 100000
assert abs(sum(dens(3 * (j + 0.5) / M) for j in range(M)) * 3 / M - 0.5) < 1e-9
assert abs(F(2) - 0.875) < 1e-12 and abs(F(0.5) - 0.0335) < 1e-4
mid = sum(dens(0.5 + 1.5 * (j + 0.5) / M) for j in range(M)) * 1.5 / M
assert abs(mid - (S(2) - S(0.5))) < 1e-9 and abs(F(2) - F(0.5) - 0.8415) < 1e-4 and abs(mid - 0.3415) < 1e-4

ALT = ("Two panels. Left: an increasing graph from 0 to 1 over the interval from 0 to 3, with an upward jump of 0.3 "
       "at 1 and of 0.2 at 2; filled dots mark the values at the jumps and hollow dots the limits from the left. "
       "Right: a hump-shaped density curve over the interval from 0 to 3, with two vertical stems of heights 0.3 "
       "and 0.2 at 1 and 2.")


@figure("n6-omeas-stieltjes", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def stieltjes(a, b):
    a.axes(-0.5, 3.6, 0, 1.05, xlabel="x", ylabel="F", xticks=[1, 2, 3], yticks=[0.5, 1], over=0.25)
    for lo, hi in [(-0.5, 1), (1, 2), (2, 3.6)]:
        a.function(F, lo, hi - 1e-9, n=200, color="accent", width=1.2)
    for x in (1, 2):
        a.segment((x, F(x - 1e-12)), (x, F(x)), color="muted", width=0.5, dash="dashed")
        a.point((x, F(x - 1e-12)), color="accent", hollow=True, r=1.6)
        a.point((x, F(x)), color="accent", r=1.6)
    a.label((1, (F(1 - 1e-12) + F(1)) / 2), "0.3", pos="right", size="footnotesize")
    a.label((2, (F(2 - 1e-12) + F(2)) / 2), "0.2", pos="right", size="footnotesize")
    b.axes(-0.5, 3.6, 0, 0.35, xlabel="x", ylabel="", xticks=[1, 2, 3], yticks=[0.1, 0.2, 0.3], over=0.25)
    b.function(dens, 0, 3, n=200, color="accent", width=1.2)
    b.region([(0, 0)] + [(3 * j / 200, dens(3 * j / 200)) for j in range(201)] + [(3, 0)], color="accent", k=0.85)
    for x, m in ((1, 0.3), (2, 0.2)):
        b.segment((x, 0), (x, m), color="ink", width=1.0)
        b.point((x, m), color="ink", r=1.8)
    b.label((1, 0.3), r"0.3\,\delta_1", pos="left", size="footnotesize")
    b.label((2, 0.06), r"0.2\,\delta_2", pos="right", size="footnotesize", gap=3)
    b.label((2.75, dens(2.75)), "F'", pos="right", size="footnotesize", gap=4)
