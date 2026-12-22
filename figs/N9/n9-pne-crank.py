"""N9, Chapter 8, fig:pne-crank. Two steps of the explicit and of the Crank-Nicolson scheme with a large step.

N = 20 and mu = tau/delta^2 = 10, start 1 at the grid points 0.45, 0.5, 0.55 and 0 elsewhere. The program solves the
tridiagonal system, and checks the ranges -280 to 281 and -0.1215 to 0.4223, the fall of the norm from 0.3873 to 0.1803,
and the start of the exact solution, whose sine series starts with 1 on 0.425 < x < 0.575.
"""

import math

from mhb.figlib import FULL, figure

N, MU = 20, 10
START = [1.0 if j in (9, 10, 11) else 0.0 for j in range(N + 1)]


def explicit(u, mu):
    return [0.0] + [u[j] + mu * (u[j - 1] - 2 * u[j] + u[j + 1]) for j in range(1, N)] + [0.0]


def implicit(b, mu):
    c, d = [0.0] * (N + 1), [0.0] * (N + 1)
    for j in range(1, N):
        p = 1 + 2 * mu - mu * c[j - 1]
        c[j], d[j] = mu / p, (b[j] + mu * d[j - 1]) / p
    u = [0.0] * (N + 1)
    for j in range(N - 1, 0, -1):
        u[j] = d[j] + c[j] * u[j + 1]
    return u


def norm(u):
    return math.sqrt(sum(v * v for v in u) / N)


euler = explicit(explicit(START, MU), MU)
crank = START
for _ in range(2):
    crank = implicit(explicit(crank, MU / 2), MU / 2)
assert min(euler) == -280 and max(euler) == 281
assert abs(min(crank) + 0.1215) < 5e-5 and abs(max(crank) - 0.4223) < 5e-5
assert abs(norm(START) - 0.3873) < 5e-5 and abs(norm(crank) - 0.1803) < 5e-5


def exact(x, t=0.05):
    total = 0.0
    for k in range(1, 40):
        w = k * math.pi
        total += 2 * (math.cos(0.425 * w) - math.cos(0.575 * w)) / w * math.exp(-w * w * t) * math.sin(w * x)
    return total


TIME = 2 * MU / N ** 2
assert TIME == 0.05 and abs(exact(0.5) - 0.18) < 0.01 and exact(0.05) > 0

ALT = ("Two panels with dots at the 21 grid points. Left, the explicit scheme: the values jump between -280 and 281 "
       "around x = 0.5. Right, the Crank-Nicolson scheme: two peaks of 0.42 at x = 0.45 and 0.55, and "
       "values down to -0.12 beside them, while the thin exact curve is a smooth positive hump of the height 0.18.")


@figure("n9-pne-crank", size=(FULL * 0.95, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def crank_nicolson(left, right):
    left.axes(0, 1, -300, 300, xlabel="", ylabel="", xticks=[0.5, 1], yticks=[-300, 300], over=0.05,
              halo=("x0.5",))
    right.axes(0, 1, -0.2, 0.5, xlabel="", ylabel="", xticks=[0.5, 1], yticks=[-0.2, 0.2, 0.4], over=0.05,
               halo=("x0.5",))
    right.function(exact, 0, 1, n=200, color="muted", width=0.7)
    for c, u, col, name in ((left, euler, "series1", "explicit"), (right, crank, "series2", "Crank-Nicolson")):
        c.path([(j / N, v) for j, v in enumerate(u)], color=col, width=0.6)
        for j, v in enumerate(u):
            c.point((j / N, v), color=col, r=1.3)
        c.label((1.06, 0), "x", pos="right", gap=3)
        c.caption = name
