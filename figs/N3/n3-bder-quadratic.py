"""N3, Chapter 11, fig:bder-quadratic.

The errors max |u_k - u| for the discrete problem -u'' = e^u, u(0) = u(1) = 0 on 99 interior points, from u_0 = 0,
on a log scale. Newton's method (dots): 0.1405, 1.0e-3, 6.0e-8, then the rounding level near 1e-16. The number of
correct digits about doubles at each step. The fixed point iteration u_{k+1} = T^(-1) e^(u_k), where T is the second
difference matrix (squares): the ratio of two errors settles at 0.1145, so each step gains about 0.94 digits.

The method: the program runs both iterations, takes the last Newton iterate as the solution u, and checks the
errors and the ratio.
"""

import math

from mhb.figlib import FULL, figure

N = 99
H = 1 / (N + 1)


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


def newton_step(u):
    f = [(-(u[i - 1] if i else 0) + 2 * u[i] - (u[i + 1] if i < N - 1 else 0)) / H ** 2 - math.exp(u[i])
         for i in range(N)]
    s = thomas([-1 / H ** 2] * N, [2 / H ** 2 - math.exp(t) for t in u], [-1 / H ** 2] * N, [-v for v in f])
    return [p + q for p, q in zip(u, s)]


def picard_step(u):
    return thomas([-1 / H ** 2] * N, [2 / H ** 2] * N, [-1 / H ** 2] * N, [math.exp(t) for t in u])


NEW = [[0.0] * N]
for _ in range(6):
    NEW.append(newton_step(NEW[-1]))
SOL = NEW[-1]
PIC = [[0.0] * N]
for _ in range(14):
    PIC.append(picard_step(PIC[-1]))


def err(u):
    return max(abs(p - q) for p, q in zip(u, SOL))


EN = [err(u) for u in NEW[:4]]
EP = [err(u) for u in PIC]
assert abs(EN[0] - 0.1405) < 1e-4 and abs(EN[1] - 1.045e-3) < 1e-5 and abs(EN[2] - 6.02e-8) < 1e-9
assert EN[3] < 1e-15
assert all(abs(EP[k + 1] / EP[k] - 0.1145) < 0.005 for k in range(3, 12))
FLOOR = 1e-16
ALT = ("Axes with the step k from 0 to 14 and the error on a log scale from 1 down to 10 to the minus 16. A row of "
       "hollow dots falls along a straight line, about one power of ten per step. Four filled dots fall faster and "
       "faster, from 0.14 to 10 to the minus 3, then to about 10 to the minus 7, then the rounding level.")


@figure("n3-bder-quadratic", size=(FULL * 0.62, 2.2), aspect="auto", alt=ALT)
def quadratic(c):
    c.axes(0, 14.5, -16.5, 0.3, xlabel="k", ylabel=r"\log_{10} e_k", xticks=[2, 4, 6, 8, 10, 12, 14],
           yticks=[-15, -10, -5], over=0.5, origin=(0, -16.5), zero="")
    c.polyline([(k, math.log10(e)) for k, e in enumerate(EP)], color="series2", width=0.5, dash="dashed")
    for k, e in enumerate(EP):
        c.point((k, math.log10(e)), color="series2", r=1.3, hollow=True)
    c.polyline([(k, math.log10(max(e, FLOOR))) for k, e in enumerate(EN)], color="series1", width=0.6)
    for k, e in enumerate(EN):
        c.point((k, math.log10(max(e, FLOOR))), color="series1", r=1.5)
    c.label((2, math.log10(EN[2])), r"\text{Newton}", pos="right", size="scriptsize", color="series1")
    c.label((9, math.log10(EP[9])), r"\text{fixed point}", pos="above right", size="scriptsize", color="series2")
