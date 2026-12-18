"""N6, Chapter 9, fig:radn-von-neumann. Von Neumann's proof of the Radon-Nikodym theorem on one example.

mu = m and nu = 2x dx on [0, 1], so rho = mu + nu has the density 1 + 2x. The function h = 2x / (1 + 2x) represents
f -> int f dnu on L^2(rho), and g = h / (1 - h) = 2x is the density of nu. Left: the three densities. Right: h, with
values in [0, 1], and g.

The program checks int f dnu = int f h drho for the test functions 1, x, x^2 and cos(3x), and checks g = 2x.
"""

import math

from mhb.figlib import FULL, figure


def h(x):
    return 2 * x / (1 + 2 * x)


def mid(fn, n=20000):
    return sum(fn((i + 0.5) / n) for i in range(n)) / n


for t in (lambda x: 1.0, lambda x: x, lambda x: x * x, lambda x: math.cos(3 * x)):
    lhs = mid(lambda x: t(x) * 2 * x)
    rhs = mid(lambda x: t(x) * h(x) * (1 + 2 * x))
    assert abs(lhs - rhs) < 1e-9
for x in (0.1, 0.5, 0.9):
    assert abs(h(x) / (1 - h(x)) - 2 * x) < 1e-12 and 0 <= h(x) <= 1

ALT = ("Two graphs on [0, 1]. Left: three lines, the constant 1, the line 2x and the line 1 + 2x, which is their sum. "
       "Right: the curve h = 2x/(1 + 2x), which rises from 0 to 2/3 and stays below the dashed line y = 1, and the "
       "line g = 2x.")


@figure("n6-radn-von-neumann", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def vonneumann(p, q):
    p.axes(0, 1.08, 0, 3.2, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[1, 2, 3], over=0.06)
    p.function(lambda x: 1.0, 0, 1, n=2, color="muted", width=1.1)
    p.function(lambda x: 2 * x, 0, 1, n=2, color="accent", width=1.1)
    p.function(lambda x: 1 + 2 * x, 0, 1, n=2, color="ink", width=1.1)
    p.label((1, 1), r"\mu", pos="right", size="small")
    p.label((1, 2), r"\nu", pos="right", size="small")
    p.label((1, 3), r"\rho", pos="right", size="small")
    p.caption = "the densities"
    q.axes(0, 1.08, 0, 2.2, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[1, 2], over=0.06)
    q.segment((0, 1), (1, 1), color="muted", width=0.6, dash="dashed")
    q.function(h, 0, 1, n=200, color="accent", width=1.2)
    q.function(lambda x: 2 * x, 0, 1, n=2, color="ink", width=1.1)
    q.label((1, h(1)), "h", pos="right", size="small")
    q.label((1, 2), "g", pos="right", size="small")
    q.caption = r"$h$ and $g = h / (1 - h)$"
