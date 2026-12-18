"""A6, Chapter 4, fig:pidm-chip-firing. Five firings on the cycle C_5 from four chips on vertex 0.

The program fires the vertices 0, 0, 1, 4, 0 in turn, checks before each firing that the vertex has at least its
degree 2 of chips, checks the six configurations of the caption, checks that the last one is c - L f with
f = (3, 1, 0, 0, 1) and the Laplacian L of C_5, and checks that it is stable, so that no vertex can fire.
"""

from math import cos, pi, sin

from mhb.figlib import FULL, figure

N = 5
NB = {v: [(v - 1) % N, (v + 1) % N] for v in range(N)}
FIRE = [0, 0, 1, 4, 0]
C = [[4, 0, 0, 0, 0]]
for v in FIRE:
    c = list(C[-1])
    assert c[v] >= 2
    c[v] -= 2
    for w in NB[v]:
        c[w] += 1
    C.append(c)
assert C == [[4, 0, 0, 0, 0], [2, 1, 0, 0, 1], [0, 2, 0, 0, 2], [1, 0, 1, 0, 2], [2, 0, 1, 1, 0], [0, 1, 1, 1, 1]]
L = [[2 if i == j else (-1 if j in NB[i] else 0) for j in range(N)] for i in range(N)]
f = [FIRE.count(v) for v in range(N)]
assert f == [3, 1, 0, 0, 1]
assert [C[0][i] - sum(L[i][j] * f[j] for j in range(N)) for i in range(N)] == C[-1]
assert all(x < 2 for x in C[-1])

ALT = ("Six copies of the cycle on five vertices 0 to 4 in a row, joined by arrows. Each vertex shows its number of "
       "chips. The configurations are (4, 0, 0, 0, 0), (2, 1, 0, 0, 1), (0, 2, 0, 0, 2), (1, 0, 1, 0, 2), "
       "(2, 0, 1, 1, 0) and (0, 1, 1, 1, 1). In each of the first five copies the vertex that fires next is coloured: "
       "0, 0, 1, 4, 0. The vertex numbers are written outside the first copy.")

R = 0.62


def spot(v, x0):
    a = pi / 2 - 2 * pi * v / N
    return (x0 + R * cos(a), R * sin(a))


@figure("a6-pidm-chip-firing", size=(FULL, 1.25), alt=ALT)
def chips(c):
    dx = 2.05
    for k, conf in enumerate(C):
        x0 = k * dx
        for v in range(N):
            p, q = spot(v, x0), spot((v + 1) % N, x0)
            u = ((q[0] - p[0]) / 0.73, (q[1] - p[1]) / 0.73)
            n = (u[0] ** 2 + u[1] ** 2) ** 0.5
            e = (0.17 * u[0] / n, 0.17 * u[1] / n)
            c.segment((p[0] + e[0], p[1] + e[1]), (q[0] - e[0], q[1] - e[1]), color="muted", width=0.6)
        for v in range(N):
            firing = k < len(FIRE) and FIRE[k] == v
            p = spot(v, x0)
            c.circle(p, 0.17, color="series2" if firing else "ink", width=0.6)
            if firing:
                c.region([(p[0] + 0.17 * cos(t * pi / 12), p[1] + 0.17 * sin(t * pi / 12)) for t in range(24)],
                         color="series2", k=0.35)
            c.label(p, str(conf[v]), pos="center", size="scriptsize", gap=0)
            if k == 0:
                q = spot(v, x0)
                d = (q[0] - x0, q[1])
                c.label((x0 + 1.45 * d[0], 1.45 * d[1]), str(v), pos="center", size="tiny", gap=0, color="muted")
        if k < len(FIRE):
            c.arrow((x0 + R + 0.25, 0), (x0 + dx - R - 0.25, 0), color="series2", width=0.6)
