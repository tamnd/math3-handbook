"""N3, Chapter 11, fig:bder-newton-bvp.

The discrete problem -u'' = e^u, u(0) = u(1) = 0, with the second difference on 99 interior points (h = 1/100), solved
by Newton's method as in examples/N3/newtonbvp. (a) The two solutions: the lower one with the largest value 0.1405,
reached from u_0 = 0, and the upper one with the largest value 4.0915. (b) The Newton iterates u_0, u_1, u_2 from
u_0(x) = 12 x (1 - x) and the upper solution. The largest values of the iterates are 3, 5.798, 4.936, 4.461, 4.151,
and they approach the upper solution. From u_0(x) = 10 x (1 - x) the iterates go to the lower solution instead.

The method: the program repeats the Newton step of the Go package, a tridiagonal solve for the step, and checks the
largest values against the Go tests (0.140541 and 4.0915).
"""

import math

from mhb.figlib import FULL, figure

N = 99
H = 1 / (N + 1)
X = [(i + 1) * H for i in range(N)]


def thomas(a, b, c, d):
    n = len(b)
    cp, dp = [0.0] * n, [0.0] * n
    for i in range(n):
        m = b[i] - (a[i] * cp[i - 1] if i else 0)
        if i < n - 1:
            cp[i] = c[i] / m
        dp[i] = (d[i] - (a[i] * dp[i - 1] if i else 0)) / m
    x = [0.0] * n
    x[-1] = dp[-1]
    for i in range(n - 2, -1, -1):
        x[i] = dp[i] - cp[i] * x[i + 1]
    return x


def residual(u):
    return [(-(u[i - 1] if i else 0) + 2 * u[i] - (u[i + 1] if i < N - 1 else 0)) / H ** 2 - math.exp(u[i])
            for i in range(N)]


def newton(u, steps):
    out = [u]
    for _ in range(steps):
        f = residual(u)
        s = thomas([-1 / H ** 2] * N, [2 / H ** 2 - math.exp(t) for t in u], [-1 / H ** 2] * N, [-v for v in f])
        u = [p + q for p, q in zip(u, s)]
        out.append(u)
    return out


LOW = newton([0.0] * N, 6)[-1]
UP = newton([12 * x * (1 - x) for x in X], 12)
OTHER = newton([10 * x * (1 - x) for x in X], 12)[-1]
assert abs(max(LOW) - 0.140541) < 1e-6 and abs(max(UP[-1]) - 4.0915) < 1e-4
assert abs(max(OTHER) - max(LOW)) < 1e-9
assert [round(max(u), 3) for u in UP[:5]] == [3.0, 5.798, 4.936, 4.461, 4.151]
COLS = ("series1", "series2", "series3", "series4")


def graph(u):
    return [(0.0, 0.0)] + list(zip(X, u)) + [(1.0, 0.0)]


ALT = ("Two panels with x from 0 to 1. Left: two hump-shaped solutions vanishing at both ends, a low one with "
       "height 0.14 and a tall one with height 4.09. Right: three Newton iterates starting from a parabola of "
       "height 3; the next iterate overshoots to height 5.8, and the third comes down toward the tall "
       "solution, drawn in black.")


@figure("n3-bder-newton-bvp", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def bvp(a, b):
    a.view(-0.18, 1.22, -0.5, 6.4)
    a.axes(0, 1.05, 0, 6.0, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[2, 4], over=0.06)
    a.curve(graph(LOW), color="series1", width=1.0)
    a.curve(graph(UP[-1]), color="series2", width=1.0, dash="dashed")
    a.label((0.5, max(LOW)), r"0.14", pos="above", size="scriptsize", color="series1")
    a.label((0.5, max(UP[-1])), r"4.09", pos="above", size="scriptsize", color="series2")
    a.caption = r"the two solutions"
    b.view(-0.18, 1.22, -0.5, 6.4)
    b.axes(0, 1.05, 0, 6.0, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[2, 4], over=0.06)
    for k, (u, col) in enumerate(zip(UP[:3], COLS)):
        b.curve(graph(u), color=col, width=0.7, dash="solid" if k % 2 == 0 else "dashed")
        b.label((0.5, max(u)), f"u_{k}", pos="above", size="scriptsize", color=col)
    b.curve(graph(UP[-1]), color="ink", width=1.0)
    b.caption = r"Newton iterates from $12x(1 - x)$"
