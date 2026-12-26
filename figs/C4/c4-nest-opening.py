"""C4, Chapter 7, fig:nest-opening. Gradient descent and Nesterov's method on the valley f(x, y) = (x^2 + 100 y^2)/2
from (1, 1).

The valley has mu = 1 and L = kappa = 100. Each method takes gradient steps of size 1/L = 1/100, and a step of this
size removes the coordinate y at once, since it multiplies y by 1 - kappa/L = 0. So from k = 1 on, each method walks
along the floor of the valley, and the figure plots the first coordinate x_k against k. Gradient descent multiplies
x by 1 - 1/kappa = 0.99 in each step and crawls: x_100 = 0.366. Nesterov's method with the constant momentum
(sqrt(kappa) - 1)/(sqrt(kappa) + 1) = 9/11 falls fast and smoothly. Nesterov's method with the momentum (t_k - 1)/t_{k+1}
overshoots the minimum, reaches its lowest point -0.107 at k = 49, and settles. The program runs the three methods,
checks these numbers and checks the counts of steps to f < 10^{-6}: 653, 84 and 100 (TestCounts)."""

import math

from mhb.figlib import WIDE, figure

KAPPA = 100.0
Q = 1 / math.sqrt(KAPPA)
BETA = (1 - Q) / (1 + Q)


def f(p):
    return (p[0] ** 2 + KAPPA * p[1] ** 2) / 2


def grad(p):
    return (p[0], KAPPA * p[1])


def gd(n):
    x, out = (1.0, 1.0), [(1.0, 1.0)]
    for _ in range(n):
        g = grad(x)
        x = (x[0] - g[0] / KAPPA, x[1] - g[1] / KAPPA)
        out.append(x)
    return out


def constant(n):
    x = prev = (1.0, 1.0)
    out = [x]
    for _ in range(n):
        y = tuple(x[i] + BETA * (x[i] - prev[i]) for i in range(2))
        g = grad(y)
        prev, x = x, tuple(y[i] - g[i] / KAPPA for i in range(2))
        out.append(x)
    return out


def tk(n):
    x = y = (1.0, 1.0)
    t, out = 1.0, [x]
    for _ in range(n):
        g = grad(y)
        xn = tuple(y[i] - g[i] / KAPPA for i in range(2))
        tn = (1 + math.sqrt(1 + 4 * t * t)) / 2
        y = tuple(xn[i] + (t - 1) / tn * (xn[i] - x[i]) for i in range(2))
        x, t = xn, tn
        out.append(x)
    return out


N = 700
RUNS = {"gd": gd(N), "constant": constant(N), "tk": tk(N)}
for r in RUNS.values():
    assert all(p[1] == 0 for p in r[1:])


def first_below(r, eps):
    return min(k for k, p in enumerate(r) if f(p) < eps)


assert [first_below(RUNS[m], 1e-6) for m in ("gd", "constant", "tk")] == [653, 84, 100]
assert abs(RUNS["gd"][100][0] - 0.99 ** 100) < 1e-12 and round(RUNS["gd"][100][0], 3) == 0.366
XS = [p[0] for p in RUNS["tk"]]
assert XS.index(min(XS)) == 49 and round(min(XS), 3) == -0.107
assert min(p[0] for p in RUNS["constant"]) >= 0

KMAX = 150
ALT = ("A plot of the first coordinate x_k against k from 0 to 150, with values from -0.2 to 1. Three curves start "
       "at 1. The curve of gradient descent falls slowly and is still above 0.2 at k = 150. The curve of Nesterov's "
       "method with constant momentum falls fast and smoothly and is close to 0 from k = 70 on. The curve of "
       "Nesterov's method with the momentum of t_k falls a little more slowly at first, crosses the other near k = "
       "28, goes below 0 to about -0.11 near k = 50, comes back above 0 near k = 70, and then settles at 0 in small "
       "waves.")


@figure("c4-nest-opening", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def opening(c):
    c.view(-8, 178, -0.3, 1.12)
    c.axes(0, 162, -0.15, 1.0, xlabel="k", ylabel="", xticks=[0, 50, 100, 150], yticks=[0, 0.5, 1],
           yticklabels=["0", "0.5", "1"], over=6)
    c.polyline([(k, RUNS["gd"][k][0]) for k in range(KMAX + 1)], color="series1", width=1.1)
    c.polyline([(k, RUNS["constant"][k][0]) for k in range(KMAX + 1)], color="series2", width=1.1, dash="dashed")
    c.polyline([(k, RUNS["tk"][k][0]) for k in range(KMAX + 1)], color="series3", width=1.1, dash="dotted")
    c.label((110, RUNS["gd"][110][0]), r"\text{gradient descent}", pos="above right", color="series1",
            size="footnotesize")
    c.label((58, 0.17), r"\text{constant momentum}", pos="right", color="series2",
            size="footnotesize")
    c.label((49, min(XS)), r"\text{momentum } (t_k - 1)/t_{k+1}", pos="below right", color="series3",
            size="footnotesize")
