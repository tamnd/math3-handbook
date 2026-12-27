"""P7, Chapter 12, fig:cvlm-submodels. Curves of laws (1 + t g) dP through the exponential law with the mean 1, and the
bound for the mean along them. With f(x) = (x - 1) 1{|x - 1| <= c} and g = f - E f the bound is (E (x - 1) g)^2/E g^2. The program
computes the means by sums over a grid and checks the bound (ln 2)^2 for g = sign(x - ln 2).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

STEP = 0.002
X = (np.arange(20000) + 0.5) * STEP
P = np.exp(-X) * STEP
T = 0.4


def direction(c):
    f = np.where(np.abs(X - 1) <= c, X - 1, 0.0)
    return f - float(np.sum(f * P))


def bound(g):
    return float(np.sum((X - 1) * g * P)) ** 2 / float(np.sum(g * g * P))


SIGN = np.sign(X - math.log(2))
assert abs(P.sum() - 1) < 1e-5 and abs(float(np.sum((X - 1) ** 2 * P)) - 1) < 1e-4
assert abs(bound(SIGN) - math.log(2) ** 2) < 1e-3 and abs(math.log(2) ** 2 - 0.480) < 5e-4
CS = [0.02] + [0.1 * k for k in range(1, 81)]
V = [(c, bound(direction(c))) for c in CS]
assert all(b[1] > a[1] for a, b in zip(V, V[1:])) and 0.98 < V[-1][1] < 1
SHIFT = -math.exp(-3) * 3   # the mean of f for c = 2
G2 = direction(2)
assert abs(-SHIFT - float(G2[np.argmin(np.abs(X - 3.5))])) < 1e-4 and 1 + T * G2.min() > 0


def tilted(x, g):
    return (x, math.exp(-x) * (1 + T * g))


LOW = [0.05 * k for k in range(61)]
ALT = ("(a) Densities from x = 0 to 5. The solid curve falls from 1 toward 0. The dashed curve starts at 0.6 and jumps up at x = 0.69, "
       "from below the solid curve to above it. The thick colored curve starts at 0.66, crosses the solid curve near x = 0.85, stays "
       "above it, and jumps down near it at x = 3. (b) A curve that rises from 0 toward a dashed line at the height 1. It crosses a dotted "
       "line at the height 0.48.")


@figure("p7-cvlm-submodels", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def submodels(a, b):
    a.axes(0, 5, 0, 1.08, xlabel="x", ylabel="", xticks=[1, 2, 3, 4], yticks=[0.5, 1], over=0.0, zero="0")
    a.curve([(0.05 * k, math.exp(-0.05 * k)) for k in range(101)], color="ink", width=0.9)
    m = math.log(2)
    a.curve([tilted(x, -1) for x in LOW if x < m] + [tilted(m, -1), tilted(m, 1)] + [tilted(0.05 * k, 1) for k in range(14, 101)],
            color="ink", width=0.9, dash="dashed")
    a.curve([tilted(x, x - 1 - SHIFT) for x in LOW] + [tilted(3, -SHIFT)] + [tilted(0.05 * k, -SHIFT) for k in range(61, 101)], width=1.8)
    b.axes(0, 8, 0, 1.08, xlabel="c", ylabel="", xticks=[2, 4, 6, 8], yticks=[0.5, 1], over=0.0, zero="0")
    b.segment((0, 1), (8, 1), color="ink", width=0.9, dash="dashed")
    b.segment((0, m * m), (8, m * m), color="ink", width=0.9, dash="dotted")
    b.curve([(0, 0)] + V)
    a.caption = "densities"
    b.caption = "bounds"
