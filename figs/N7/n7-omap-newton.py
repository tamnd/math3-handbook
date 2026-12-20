"""N7, Chapter 5, fig:omap-newton. Newton's method for u + V(u^2) = g on C[0, 1], with g(x) = x/2.

The equation means u(x) + integral of u^2 over [0, x] = x/2. Its solution is u(x) = tanh(x/sqrt 2)/sqrt 2, since this
u has u(0) = 0 and u' = 1/2 - u^2. Newton's method starts at u_0 = 0. The derivative of F(u) = u + V(u^2) at a is
h -> h + 2V(a h), so the next iterate solves the linear equation u + V(2 a u - a^2) = g. The program solves it on the
grid of the points i/m, m = 16000, with trapezoid sums, as alg:omap-newton does. It checks u_1 = g, and the errors
||u_k - u||_inf of about 0.0695, 6.66e-4 and 3.07e-8 for k = 1, 2, 3.
"""

import math

from mhb.figlib import FULL, figure

M = 16000


def exact(x):
    return math.tanh(x / math.sqrt(2)) / math.sqrt(2)


def newton(m, steps):
    h = 1 / m
    a = [0.0] * (m + 1)
    its = [a]
    for _ in range(steps):
        u = [0.0] * (m + 1)
        s = 0.0
        for i in range(1, m + 1):
            s += h / 2 * (2 * a[i - 1] * u[i - 1] - a[i - 1] ** 2)
            u[i] = (i * h / 2 - s + h / 2 * a[i] ** 2) / (1 + h * a[i])
            s += h / 2 * (2 * a[i] * u[i] - a[i] ** 2)
        its.append(u)
        a = u
    return its


ITS = newton(M, 3)
ERR = [max(abs(v - exact(i / M)) for i, v in enumerate(u)) for u in ITS]
assert max(abs(v - i / M / 2) for i, v in enumerate(ITS[1])) < 1e-12
assert abs(ERR[1] - 0.0695) < 1e-4 and abs(ERR[2] - 6.66e-4) < 1e-6 and abs(ERR[3] - 3.07e-8) < 1e-9

ALT = ("Two panels. Left: on the interval from 0 to 1, the straight line u_1 = x/2 and the solution u, a curve "
       "that bends below the line and ends near 0.43. Right: the logarithm to base 10 of the error of "
       "u_k for k = 0, 1, 2, 3. The dots fall from about -0.37 to -1.16, -3.18 and -7.51, faster at each step.")


@figure("n7-omap-newton", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def newton_fig(left, right):
    left.axes(0, 1.06, 0, 0.55, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[0.25, 0.5], over=0.03, zero="")
    step = M // 200
    xs = [i / M for i in range(0, M + 1, step)]
    left.path([(x, x / 2) for x in xs], color="series1", width=0.9, dash="dashed")
    left.function(exact, 0, 1, n=200, color="ink", width=0.7)
    left.label((1, 0.5), "u_1 = x/2", pos="left", size="scriptsize", color="series1", gap=4)
    left.label((1, exact(1)), "u", pos="below", size="scriptsize", gap=3)
    left.caption = "$u_1 = x/2$ and the solution $u$"
    right.axes(-0.3, 3.4, -8.2, 0.4, xlabel="k", ylabel="", xticks=[0, 1, 2, 3], yticks=[-8, -6, -4, -2], over=0.1,
               zero="")
    pts = [(k, math.log10(e)) for k, e in enumerate(ERR)]
    right.path(pts, color="series1", width=0.5, dash="dotted")
    for p in pts:
        right.point(p, r=1.5, color="series1")
    right.caption = r"$\log_{10} \lVert u_k - u \rVert_\infty$"
