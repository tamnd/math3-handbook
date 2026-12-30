"""C13, Chapter 6, fig:gssc-doeblin. The chain on [0, 1] with P(x, dy) = (1 + x y)/(1 + x/2) dy, its common part
g(y) = min over x of the density, of mass eps = 11/12, and nu = g/eps. Left: two copies from 0 and 1 coupled as in the
proof of Doeblin's theorem, drawn with numpy's generator with the seed 69 given that the first three coins come up
tails: the copies move by their own residual kernels (P(x, .) - g)/(1 - eps) up to the time 3, both move to one draw
from nu at the time 4, and then move together by P. Right: log10 of the exact d_TV(P^n(0, .), pi) =
(1/20) lambda2^(n - 1), lambda2 = 10 log(3/2) - 4, and of the bound 12^(-n), for n = 1, ..., 6. Checked: g <= p(x, .)
on a grid; the mass of g is 11/12; the 2 x 2 recursion of the densities gives the same distances as the closed form
and matches 0.05, 2.733e-3, 1.493e-4; the copies differ up to the time 3 and agree from the time 4 on."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402

EPS = 11 / 12


def p(x, y):
    return (1 + x * y) / (1 + x / 2)


def g(y):
    return np.where(y < 0.5, (1 + y) / 1.5, 1.0)


Y = np.linspace(0, 1, 2001)
assert all(np.all(g(Y) <= p(x, Y) + 1e-12) for x in np.linspace(0, 1, 51))
assert abs(np.trapezoid(g(Y), Y) - EPS) < 1e-6

rng = np.random.default_rng(69)


def step(x):
    return rng.random() if rng.random() * (1 + x / 2) < 1 else math.sqrt(rng.random())


def nu():
    return -1 + math.sqrt(1 + 1.25 * rng.random()) if rng.random() * 11 < 5 else 0.5 + 0.5 * rng.random()


def residual(x):
    while True:
        y = step(x)
        if rng.random() >= float(g(y)) / p(x, y):
            return y


T, N = 4, 8
P1, P2 = [0.0], [1.0]
for k in range(1, N + 1):
    if k < T:
        P1.append(residual(P1[-1]))
        P2.append(residual(P2[-1]))
    elif k == T:
        z = nu()
        P1.append(z)
        P2.append(z)
    else:
        z = step(P1[-1])
        P1.append(z)
        P2.append(z)
assert all(P1[k] != P2[k] for k in range(T)) and all(P1[k] == P2[k] for k in range(T, N + 1))

L = math.log(1.5)
I0, I1, I2 = 2 * L, 2 - 4 * L, -3 + 8 * L
LAM2 = 10 * L - 4
assert abs(LAM2 - (I0 + I2 - 1)) < 1e-12 and abs(LAM2 - 0.05465) < 5e-6


def tv(A, B):
    al, be = A - 0.8, B - 0.4
    y0 = min(max(-al / be, 0), 1)
    F = lambda u, v: al * (v - u) + be * (v * v - u * u) / 2  # noqa: E731
    return F(y0, 1) if be > 0 else F(0, y0)


NS = list(range(1, 7))
A, B, EX = 1.0, 0.0, []
for n in NS:
    EX.append(tv(A, B))
    A, B = A * I0 + B * I1, A * I1 + B * I2
assert all(abs(EX[n - 1] - LAM2 ** (n - 1) / 20) < 1e-12 for n in NS)
assert abs(EX[1] - 2.733e-3) < 5e-7 and abs(EX[2] - 1.493e-4) < 5e-8
BD = [12.0 ** -n for n in NS]

ALT = ("Two panels. Left: two paths over 8 steps on the interval from 0 to 1, one from 0 and one from 1; they move "
       "apart for 3 steps, join at the time 4 and then run as one path. Right: two falling straight lines on a "
       "logarithmic scale for n from 1 to 6; the exact distance starts at 0.05 and falls faster than the bound, "
       "which starts at 1/12.")


@figure("c13-gssc-doeblin", size=(FULL, 2.3), panels=2, aspect="auto", share=False, alt=ALT)
def draw(a, b):
    a.axes(0, N, 0, 1, xlabel="n", ylabel="", xticks=range(0, N + 1), yticks=[0, 0.5, 1], origin=(0, 0), over=0.15)
    a.segment((T, 0), (T, 1), color="muted", width=style.CTRL, dash="dashed")
    a.curve(list(enumerate(P1)), color="series1", width=style.VECTOR)
    a.curve(list(enumerate(P2)), color="series2", width=style.VECTOR)
    a.scatter(list(enumerate(P1)), color="series1")
    a.scatter(list(enumerate(P2))[:T], color="series2")
    a.label((T, 1.0), r"\text{heads}", pos="right", size="footnotesize")
    b.axes(0, 7, -8, 0, xlabel="n", ylabel="", xticks=range(1, 7), yticks=[-8, -6, -4, -2, 0],
           yticklabels=["10^{-8}", "10^{-6}", "10^{-4}", "10^{-2}", "1"], origin=(0, -8), over=0.5)
    b.curve([(n, math.log10(v)) for n, v in zip(NS, BD)], color="series2", width=style.VECTOR)
    b.scatter([(n, math.log10(v)) for n, v in zip(NS, BD)], color="series2")
    b.curve([(n, math.log10(v)) for n, v in zip(NS, EX)], color="series1", width=style.VECTOR)
    b.scatter([(n, math.log10(v)) for n, v in zip(NS, EX)], color="series1")
    b.label((6, math.log10(BD[-1])), "12^{-n}", pos="right", size="footnotesize")
    b.label((6, math.log10(EX[-1])), r"\text{exact}", pos="right", size="footnotesize")
