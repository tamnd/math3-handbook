"""P7, Chapter 2, fig:dcsn-two-risks. The mean squared errors of two estimates of a proportion after ten tosses.

X/10 has the error p(1 - p)/10, and (X + r/2)/(10 + r) with r = sqrt(10) has a constant one. The program computes both
by exact sums over the binomial law and compares them with the formulas.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

N, R = 10, math.sqrt(10)


def risk(p, rule):
    return sum(math.comb(N, x) * p**x * (1 - p) ** (N - x) * (rule(x) - p) ** 2 for x in range(N + 1))


FLAT = 1 / (4 * (R + 1) ** 2)
PS = np.linspace(0, 1, 101)
SHARE = [risk(p, lambda x: x / N) for p in PS]
assert max(abs(s - p * (1 - p) / N) for s, p in zip(SHARE, PS)) < 1e-15
assert max(abs(risk(p, lambda x: (x + R / 2) / (N + R)) - FLAT) for p in PS) < 1e-15
CROSS = 0.5 - math.sqrt(0.25 - N * FLAT)
assert abs(FLAT - 0.01443) < 5e-6 and abs(CROSS - 0.1749) < 5e-5

ALT = ("A graph over the chance p from 0 to 1. An arch rises from 0 to 0.025 at p = 1/2 and falls back to 0. A "
       "horizontal line at 0.0144 crosses it at two points marked with dots, near p = 0.17 and p = 0.83.")


@figure("p7-dcsn-two-risks", size=(WIDE, 1.9), aspect="auto", alt=ALT)
def two_risks(c):
    c.axes(0, 1, 0, 0.027, xlabel="p", ylabel="", xticks=[0.5, 1], yticks=[0.01, 0.02], over=0.0)
    c.curve([(float(p), s) for p, s in zip(PS, SHARE)])
    c.segment((0, FLAT), (1, FLAT), color="ink", width=1.2)
    for p in (CROSS, 1 - CROSS):
        c.point((p, FLAT), color="ink")
        c.helper((p, 0), (p, FLAT))
    c.label((0.7, 0.0212), "X/10", pos="above right", color="accent")
    c.label((0.5, FLAT), "(X + 1.58)/13.16", pos="below")
