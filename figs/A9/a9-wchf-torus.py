"""A9, Chapter 12, fig:wchf-torus. The character of L(1, 1) on the diagonal matrices of SU(3).

The program computes the sum over the eight weights at the points of a grid, compares it with |t_1 + t_2 + t_3|^2 - 1, and
finds the points with the largest value 8 and the smallest value -1.
"""

import cmath
import math

from mhb.figlib import FULL, figure

N = 24
STEP = 2 * math.pi / N
WEIGHTS = [(1, -1, 0), (-1, 1, 0), (0, 1, -1), (0, -1, 1), (1, 0, -1), (-1, 0, 1), (0, 0, 0), (0, 0, 0)]


def value(i, j):
    u, v = i * STEP, j * STEP
    t = [cmath.exp(1j * x) for x in (u, v, -u - v)]
    z = sum(t[0] ** a * t[1] ** b * t[2] ** c for a, b, c in WEIGHTS)
    assert abs(z - (abs(sum(t)) ** 2 - 1)) < 1e-9
    return z.real


GRID = {(i, j): value(i, j) for i in range(-N // 2, N // 2 + 1) for j in range(-N // 2, N // 2 + 1)}
TOP = [p for p, x in GRID.items() if abs(x - 8) < 1e-9]
LOW = [p for p, x in GRID.items() if abs(x + 1) < 1e-9]
assert sorted(TOP) == [(-8, -8), (0, 0), (8, 8)] and len(LOW) == 6 and min(GRID.values()) > -1 - 1e-9
assert set(LOW) == {(a, b) for a in (-8, 0, 8) for b in (-8, 0, 8) if a != b}
ZERO = (0, N // 2)                          # diag(1, -1, -1)
assert abs(GRID[ZERO]) < 1e-9
ALT = ("A square with the coordinates u and v from -pi to pi and a grid of dots whose size grows with the value of the "
       "character. The dots are largest around three points on the diagonal u = v, at -2 pi/3, 0 and 2 pi/3, each marked with 8. "
       "Six circles marked -1 lie at the points with u and v different and both in -2 pi/3, 0, 2 pi/3. The point u = 0, "
       "v = pi is marked with 0.")
U = 0.155


@figure("a9-wchf-torus", size=(FULL, 3.6), alt=ALT)
def torus(c):
    h = N // 2
    c.polygon([(-h * U, -h * U), (h * U, -h * U), (h * U, h * U), (-h * U, h * U)], color="muted", width=0.6)
    for (i, j), x in GRID.items():
        r = 0.068 * math.sqrt((x + 1) / 9)
        if r > 0.006 and (i, j) not in TOP:
            c.circle((i * U, j * U), r, fill="muted", color="muted", width=0.2)
    for i, j in TOP:
        c.circle((i * U, j * U), 0.15, fill="white", color="accent", width=1.4)
        c.label((i * U, j * U), "8", pos="center", size="footnotesize", color="accent")
    for i, j in LOW:
        c.circle((i * U, j * U), 0.15, fill="white", color="ink", width=0.8)
        c.label((i * U, j * U), "-1", pos="center", size="scriptsize")
    c.circle((ZERO[0] * U, ZERO[1] * U), 0.13, fill="white", color="ink", width=0.8)
    c.label((ZERO[0] * U, ZERO[1] * U), "0", pos="center", size="scriptsize")
    for k, name in ((-12, r"-\pi"), (-8, r"-\tfrac{2\pi}{3}"), (0, "0"), (8, r"\tfrac{2\pi}{3}"), (12, r"\pi")):
        c.segment((k * U, -h * U), (k * U, -h * U - 0.06), color="muted", width=0.6)
        c.segment((-h * U, k * U), (-h * U - 0.06, k * U), color="muted", width=0.6)
        c.label((k * U, -h * U - 0.06), name, pos="below", size="footnotesize", gap=4)
        c.label((-h * U - 0.06, k * U), name, pos="left", size="footnotesize", gap=4)
    c.label((h * U + 0.12, -h * U), "u", pos="right", size="small")
    c.label((-h * U, h * U + 0.12), "v", pos="above", size="small")
