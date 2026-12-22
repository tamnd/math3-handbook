"""N11, Chapter 5, fig:emx-iteration. The iterates of -v'' + 20v = 20u(1 - u) + 20u on (0, 1), from below and above.

The grid has 200 intervals. The program checks that the iterates from 0.1 sin(pi x) increase and those from 1 decrease,
at each point and in each of 400 steps, and that both have the limit 0.5887 in the middle.
"""

import math

from mhb.figlib import FULL, figure

N, MU = 200, 20


def step(u):
    """One iterate: elimination for the matrix with 2/h^2 + 20 on the diagonal and -1/h^2 beside it."""
    e, d = [0.0] * (N + 1), [0.0] * (N + 1)
    for i in range(1, N):
        q = 2 * N * N + MU - N * N * e[i - 1]
        e[i] = N * N / q
        d[i] = (MU * u[i] * (1 - u[i]) + MU * u[i] + N * N * d[i - 1]) / q
    v = [0.0] * (N + 1)
    for i in range(N - 1, 0, -1):
        v[i] = d[i] + e[i] * v[i + 1]
    return v


BELOW = [[0.1 * math.sin(math.pi * i / N) for i in range(N + 1)]]
ABOVE = [[1.0] * (N + 1)]
for _ in range(400):
    BELOW.append(step(BELOW[-1]))
    ABOVE.append(step(ABOVE[-1]))
for k in range(400):
    assert all(a <= b + 1e-14 for a, b in zip(BELOW[k], BELOW[k + 1]))
    assert all(a >= b - 1e-14 for a, b in zip(ABOVE[k], ABOVE[k + 1]))
    assert all(a <= b + 1e-14 for a, b in zip(BELOW[k], ABOVE[k]))
LIMIT = BELOW[-1]
assert abs(LIMIT[N // 2] - 0.5887) < 1e-4 and abs(ABOVE[-1][N // 2] - LIMIT[N // 2]) < 1e-9

ALT = ("Two panels over the interval from 0 to 1 with a dashed arch of the height 0.59, the limit. (a) Five arches "
       "below it, higher and higher, from 0.1 to 0.44 in the middle. (b) A horizontal line at the height 1 and four "
       "arches that sink from it toward the dashed one.")


@figure("n11-emx-iteration", size=(FULL * 0.95, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def draw(one, two):
    one.axes(0, 1, 0, 0.65, xlabel="x", ylabel="u", xticks=[0.5, 1], yticks=[0.2, 0.4, 0.6], over=0.04)
    two.axes(0, 1, 0, 1.08, xlabel="x", ylabel="u", xticks=[0.5, 1], yticks=[0.5, 1], over=0.05)
    for c, us, ks in ((one, BELOW, (0, 2, 4, 6, 8)), (two, ABOVE, (0, 1, 2, 4, 8))):
        c.path([(i / N, LIMIT[i]) for i in range(0, N + 1, 2)], color="ink", width=1.4, dash="dashed")
        for k in ks:
            c.path([(i / N, us[k][i]) for i in range(0, N + 1, 2)], color="accent", width=1.1)
    one.label((0.4, 0.048), "k = 0", pos="center", size="footnotesize")
    one.label((0.5, BELOW[8][N // 2]), "8", pos="above", size="footnotesize", gap=2)
    two.label((0.5, 1), "k = 0", pos="above", size="footnotesize", gap=2)
    two.label((0.5, ABOVE[1][N // 2]), "1", pos="above", size="footnotesize", gap=2)
