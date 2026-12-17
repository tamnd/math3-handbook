"""N10, Chapter 2, fig:hgr-koenigs. Koenigs' function of f(x) = x/2 + x^2.

phi(x) is the limit of 2^n f^n(x) (alg:hgr-koenigs), computed with n = 60 as in the Go function Koenigs of
examples/N10/linearize. The program checks the values phi(0.1) = 0.154233, phi(0.2) = 0.526459, phi(0.3) = 1.638603
and phi(-1/4) = -0.098227 quoted in the text, Schroeder's equation phi(f(x)) = phi(x)/2 to 1e-12 on a grid, the
symmetry phi(-1/2 - x) = phi(x), and the first terms x + 4x^2 + (32/3)x^3 of the power series. Panel (a) draws the
graph on the basin (-1, 1/2), cut at the height 4. Panel (b) draws log10 x_n and log10 phi(x_n) against n for the
orbit of x_0 = 0.4: the second is a straight line of slope -log10 2, and the first approaches it.
"""

import math

from mhb.figlib import FULL, figure, style


def f(x):
    return x / 2 + x * x


def phi(x, n=60):
    y, p = x, 1.0
    for _ in range(n):
        y = f(y)
        p *= 0.5
    return y / p


for x, v in [(0.1, 0.154233), (0.2, 0.526459), (0.3, 1.638603), (-0.25, -0.098227)]:
    assert abs(phi(x) - v) < 5e-7
for k in range(-95, 48):
    x = k / 100
    assert abs(phi(f(x)) - phi(x) / 2) < 1e-12 * max(1, abs(phi(x)))
    assert abs(phi(-0.5 - x) - phi(x)) < 1e-12 * max(1, abs(phi(x)))
for x in (1e-3, -1e-3, 2e-3):
    assert abs(phi(x) - (x + 4 * x * x + 32 / 3 * x ** 3)) < 200 * abs(x) ** 4

X0, NS = 0.4, 13
ORB = [X0]
for _ in range(NS - 1):
    ORB.append(f(ORB[-1]))
LX = [math.log10(x) for x in ORB]
LP = [math.log10(phi(X0) / 2 ** n) for n in range(NS)]
assert all(abs(math.log10(phi(x)) - lp) < 1e-12 for x, lp in zip(ORB, LP))
assert all(b - a < 1e-12 for a, b in zip(LX, LX[1:]))  # the orbit decreases
gaps = [p - x for x, p in zip(LX, LP)]
assert all(g2 < g1 for g1, g2 in zip(gaps, gaps[1:])) and gaps[-1] < 0.005

ALT = ("Two panels. Left: the graph of phi over the interval from -1 to 1/2, a U-shaped accent curve with its lowest "
       "point slightly below zero at x = -1/4, rising steeply at both ends, with a dashed cubic that follows it near "
       "0. Right: two rows of dots against n from 0 to 12 on a logarithmic vertical scale; the accent dots lie on a "
       "straight falling line, and the ink dots start below it and merge with it.")

YT = [-3, -2, -1, 0, 1]


@figure("n10-hgr-koenigs", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def koenigs(a, b):
    a.axes(-1, 0.5, -0.5, 4, xticks=[-1, -0.5, 0.5], yticks=[1, 2, 3, 4], xlabel="x", ylabel="", zero="")
    a.function(phi, -0.99, 0.49, n=300, ymax=4, color="accent", width=style.CURVE)
    a.function(lambda x: x + 4 * x * x + 32 / 3 * x ** 3, -0.32, 0.4, n=80, color="ink", width=style.VECTOR,
               dash="dashed")
    for x in (-1, 0.5):
        a.segment((x, -0.5), (x, 4), color="muted", width=style.CTRL, dash="dotted")
    a.caption = r"$\varphi$ on $(-1, \frac12)$"
    b.axes(0, 12.5, -3, 1, xticks=[0, 4, 8, 12], yticks=YT, yticklabels=[f"10^{{{k}}}" for k in YT],
           xlabel="n", ylabel="", origin=(0, -3), zero="")
    b.path(list(zip(range(NS), LP)), color="accent", width=style.CTRL, dash="dashed")
    for n in range(NS):
        b.point((n, LP[n]), r=1.4, color="accent")
        b.point((n, LX[n]), r=1.2, color="ink")
    b.caption = r"$x_n$ and $\varphi(x_n)$"
