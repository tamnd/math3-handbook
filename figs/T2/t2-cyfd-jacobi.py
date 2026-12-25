"""T2, Chapter 9, fig:cyfd-jacobi. The cubic Jacobi sums J(chi, chi) for p = 7, 13 and 19 in Z[omega].

chi has the value omega at the smallest primitive root. The program finds J = a + b omega by counting, checks the norm p,
4p = A^2 + 27B^2 with A = 2a - b = 1 modulo 3, and that x^3 + y^3 = 1 has p - 2 + A points by a direct count.
"""

import math

from mhb.figlib import FULL, figure, tint

R3 = math.sqrt(3)


def jacobi(p):
    g = next(g for g in range(2, p) if len({pow(g, k, p) for k in range(p - 1)}) == p - 1)
    ind = {pow(g, k, p): k % 3 for k in range(p - 1)}
    n = [0, 0, 0]
    for t in range(2, p):
        n[(ind[t] + ind[(1 - t) % p]) % 3] += 1
    return n[0] - n[2], n[1] - n[2]


DATA = {}
for p in (7, 13, 19):
    a, b = jacobi(p)
    A, B = 2 * a - b, b // 3
    assert a * a - a * b + b * b == p and b == 3 * B and 4 * p == A * A + 27 * B * B and A % 3 == 1
    assert sum((x ** 3 + y ** 3 - 1) % p == 0 for x in range(p) for y in range(p)) == p - 2 + A
    DATA[p] = (a, b, A)
assert DATA == {7: (-1, -3, 1), 13: (-4, -3, -5), 19: (2, -3, 7)}

ALT = ("Three panels with the triangular lattice Z[omega] and a circle of radius sqrt(p), for p = 7, 13 and 19. The points J "
       "and its conjugate are lattice points on the circle, joined by a vertical line that meets the real axis at A/2. This "
       "is at 1/2, -5/2 and 7/2.")
M = 5.0


@figure("t2-cyfd-jacobi", size=(FULL, 2.2), panels=3, alt=ALT)
def plot(*cs):
    for c, (p, (a, b, A)) in zip(cs, DATA.items()):
        c.view(-M, M, -M, M)
        c.segment((-M, 0), (M, 0), color="muted", width=0.4)
        c.segment((0, -M), (0, M), color="muted", width=0.4)
        for m in range(-9, 10):
            for n in range(-6, 7):
                x, y = m - n / 2, n * R3 / 2
                if max(abs(x), abs(y)) < M - 0.05:
                    c.point((x, y), color=tint("ink", 0.45), r=0.8)
        c.circle((0, 0), math.sqrt(p), color=tint("accent", 0.6), width=0.8)
        x, y = a - b / 2, b * R3 / 2
        assert abs(2 * x - A) < 1e-12
        c.segment((x, y), (x, -y), color="accent", width=0.8, dash="dashed")
        out = x + math.copysign(0.08, x)
        for yy, name in ((y, "J"), (-y, r"\bar J")):
            c.point((x, yy), color="accent", r=2.3)
            c.label((out, yy + math.copysign(0.78, yy)), name, pos="center", color="accent", size="scriptsize")
        c.point((x, 0), r=1.5)
        c.label((x + (-0.62 if A == 7 else 0.62 if A == 1 else 0.82), 0.43), f"{A}/2", pos="center", size="scriptsize")
        c.caption = rf"$p = {p}$, $J = {a} - {-b}\omega$, $A = {A}$"
