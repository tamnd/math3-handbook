"""N12, Chapter 6, fig:qfrm-extensions. First eigenfunctions of self-adjoint extensions of -d^2/dx^2 on (0, 1).

(a) Dirichlet sqrt(2) sin(pi x); Robin cos k (x - 1/2) with k tan(k/2) = h for h = 1 and h = 10, normalized in L^2;
Neumann 1. (b) Krein: the eigenvalue 0 with the eigenfunctions 1 and sqrt(12) (x - 1/2), which satisfy
u'(0) = u'(1) = u(1) - u(0). The program checks the Robin conditions u'(0) = h u(0), the norms, and the Krein
conditions.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def bisect(f, a, b):
    fa = f(a)
    for _ in range(200):
        m = (a + b) / 2
        if fa * f(m) <= 0:
            b = m
        else:
            a, fa = m, f(m)
    return (a + b) / 2


def robin(h):
    k = bisect(lambda k: k * math.sin(k / 2) - h * math.cos(k / 2), 1e-9, math.pi)
    c = 1 / math.sqrt(0.5 + math.sin(k) / (2 * k))
    return k, (lambda x: c * math.cos(k * (x - 0.5))), (lambda x: -c * k * math.sin(k * (x - 0.5)))


X = np.linspace(0, 1, 20001)
DX = X[1] - X[0]
R = {}
for h in (1.0, 10.0):
    k, u, du = robin(h)
    assert abs(du(0) - h * u(0)) < 1e-9 and abs(du(1) + h * u(1)) < 1e-9
    y = np.array([u(x) for x in X]) ** 2
    assert abs(DX * (y.sum() - (y[0] + y[-1]) / 2) - 1) < 1e-8
    R[h] = (k * k, u)
assert round(R[1.0][0], 4) == 1.7071 and round(R[10.0][0], 4) == 6.9047
s12 = math.sqrt(12)
odd = lambda x: s12 * (x - 0.5)
assert abs(s12 - (odd(1) - odd(0))) < 1e-12          # u'(0) = u'(1) = u(1) - u(0)
assert abs(s12 * s12 / 12 - 1) < 1e-12                # int_0^1 12 (x - 1/2)^2 = 1

ALT = ("Two panels on the interval from 0 to 1. (a) Four curves: the Dirichlet sine arch, 0 at both ends and about "
       "1.41 in the middle; the Robin curve for h = 10, close to it but positive at the ends; the flatter Robin curve "
       "for h = 1; the horizontal Neumann line at height 1. (b) The Krein extension: the horizontal line at height 1 "
       "and the rising straight line from about -1.73 to 1.73.")


@figure("n12-qfrm-extensions", size=(FULL, 2.4), panels=2, aspect="auto", share=False, alt=ALT)
def extensions(a, b):
    a.axes(0, 1, 0, 1.55, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[0.5, 1, 1.5], over=0.06)
    a.function(lambda x: math.sqrt(2) * math.sin(math.pi * x), 0, 1, color="series1")
    a.function(R[10.0][1], 0, 1, color="series2", width=0.9)
    a.function(R[1.0][1], 0, 1, color="series3", width=0.9)
    a.function(lambda x: 1.0, 0, 1, n=2, color="series4", width=0.9)
    a.label((0.5, math.sqrt(2)), r"\text{Dirichlet}", pos="above", size="scriptsize", color="series1", gap=1)
    a.label((0.06, R[10.0][1](0.06)), r"h = 10", pos="right", size="scriptsize", color="series2", gap=3)
    a.label((0.2, R[1.0][1](0.2)), r"h = 1", pos="below right", size="scriptsize", color="series3", gap=1)
    a.label((0.9, 1.0), r"\text{Neumann}", pos="below", size="scriptsize", color="series4", gap=2)
    a.caption = "Dirichlet, Robin, Neumann"
    b.axes(0, 1, -1.9, 1.9, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[-1, 1], over=0.06)
    b.function(lambda x: 1.0, 0, 1, n=2, color="series1")
    b.function(odd, 0, 1, n=2, color="series2")
    b.label((0.15, 1.0), r"1", pos="above", size="scriptsize", color="series1")
    b.label((0.85, odd(0.85)), r"\sqrt{12}\,(x - \tfrac12)", pos="right", size="scriptsize", color="series2",
            gap=3)
    b.caption = r"Krein, eigenvalue $0$"
