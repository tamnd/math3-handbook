"""N4, Chapter 5, fig:lvar-euler-cauchy. The solutions cos(ln t) and sin(ln t) of t^2 y'' + t y' + y = 0.

Left panel against t in (0, 1.5], right panel against s = ln t in [-12, 0.5]. The program checks the equation by
central differences at 50 points of [0.05, 1.5] to 1e-5, and that the zeros of the two functions alternate.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

for t in np.linspace(0.05, 1.5, 50):
    for g in (lambda u: math.cos(math.log(u)), lambda u: math.sin(math.log(u))):
        h = 1e-4 * t
        d1 = (g(t + h) - g(t - h)) / (2 * h)
        d2 = (g(t + h) - 2 * g(t) + g(t - h)) / (h * h)
        assert abs(t * t * d2 + t * d1 + g(t)) < 1e-5
SS = np.linspace(-12.0, math.log(1.5), 3001)
Z = sorted([(-math.pi / 2 - k * math.pi, "c") for k in range(-1, 4)] + [(-k * math.pi, "s") for k in range(0, 4)])
assert all(p[1] != q[1] for p, q in zip(Z, Z[1:]))

ALT = ("Two panels. Left: against t from 0 to 1.5, a solid and a dashed curve that oscillate between minus 1 and 1 "
       "ever faster as t approaches 0, with zeros that alternate. Right: the same two curves against the logarithm "
       "of t from minus 12 to 0.5, where they are a cosine and a sine wave of period 2 pi.")
H_IN = 1.9


@figure("n4-lvar-euler-cauchy", size=(FULL, H_IN), panels=2, aspect="auto", alt=ALT)
def euler_cauchy(a, b):
    a.view(-0.1, 1.68, -1.35, 1.45)
    a.axes(0, 1.5, -1.15, 1.15, xlabel="t", ylabel="y", xticks=[0.5, 1, 1.5], yticks=[-1, 1], halo=True)
    ts = np.exp(SS)
    a.path([(float(t), math.sin(s)) for t, s in zip(ts, SS)], color="series2", width=style.VECTOR, dash="dashed")
    a.path([(float(t), math.cos(s)) for t, s in zip(ts, SS)], color="series1", width=style.CURVE)
    a.caption = r"against $t$"
    b.view(-12.6, 1.4, -1.35, 1.45)
    b.axes(-12, 0.5, -1.15, 1.15, xlabel=r"\ln t", ylabel="y", xticks=[-12, -8, -4], yticks=[-1, 1],
           zero="", halo=True)
    b.path([(float(s), math.sin(s)) for s in SS[::5]], color="series2", width=style.VECTOR, dash="dashed")
    b.path([(float(s), math.cos(s)) for s in SS[::5]], color="series1", width=style.CURVE)
    b.caption = r"against $\ln t$"
