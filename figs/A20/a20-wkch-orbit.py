"""A20, Chapter 7, fig:wkch-orbit. For affine sl2 and Lambda = Lambda_0, the points (a, b) with
w(Lambda + rho) = Lambda + rho - a alpha_0 - b alpha_1, with the signs (-1)^l(w), in the box a <= 16, b <= 18.
Checked: the points lie on the parabola (a - b)^2 = 2a + b, the signs agree with the numerator of the program
examples/A20/character for the terms of height <= 14, and every point of S(Lambda_0) in the box (every point
(a, b) with a, b >= 0 integers on the parabola) lies in the orbit."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

A = ((2, -2), (-2, 2))
M = (2, 1)          # <Lambda_0 + rho, alpha_i^vee>
AMAX, BMAX = 16, 18

# beta = Lambda + rho - w(Lambda + rho); r_i maps it to beta + <Lambda + rho - beta, alpha_i^vee> alpha_i.
orbit = {(0, 0): 1}
frontier = [((0, 0), 1)]
while frontier:
    nxt = []
    for x, s in frontier:
        for i in range(2):
            pair = M[i] - (A[i][0] * x[0] + A[i][1] * x[1])
            y = list(x)
            y[i] += pair
            y = tuple(y)
            if sum(y) > sum(x) and y[0] <= AMAX + 8 and y[1] <= BMAX + 8 and y not in orbit:
                orbit[y] = -s
                nxt.append((y, -s))
    frontier = nxt
orbit = {p: s for p, s in orbit.items() if p[0] <= AMAX and p[1] <= BMAX}

assert all((a - b) ** 2 == 2 * a + b for (a, b) in orbit)
NUMERATOR = {(0, 0): 1, (2, 0): -1, (0, 1): -1, (2, 5): 1, (4, 1): 1, (4, 8): -1}   # height <= 14
assert {p: s for p, s in orbit.items() if sum(p) <= 14} == NUMERATOR
SPHERE = {(a, b) for a in range(AMAX + 1) for b in range(BMAX + 1) if (a - b) ** 2 == 2 * a + b}
assert SPHERE == set(orbit), (SPHERE, orbit)
assert len(orbit) == 9

ALT = ("A grid of degrees (a, b), a from 0 to 16 across and b from 0 to 18 up. A parabola opens up and to the "
       "right from the origin. Nine black dots on it carry signs: plus at (0, 0); minus at (2, 0) and (0, 1); plus "
       "at (4, 1) and (2, 5); minus at (10, 5) and (4, 8); plus at (14, 8) and (10, 16).")


@figure("a20-wkch-orbit", size=(FULL, 3.4), panels=1, aspect="equal", alt=ALT)
def draw(c):
    c.view(-1.2, AMAX + 1.2, -1.2, BMAX + 0.8)
    c.grid(0, AMAX, 0, BMAX, step=1.0)
    # n = a - b gives a = (n^2 + n)/3; the curve ends where b = BMAX and where a = AMAX.
    lo, hi = 1 - (1 + 3 * BMAX) ** 0.5, ((1 + 12 * AMAX) ** 0.5 - 1) / 2
    pts = []
    for k in range(141):
        n = lo + (hi - lo) * k / 140
        a = (n * n + n) / 3
        pts.append((a, a - n))
    c.curve(pts, color="accent", width=0.8)
    for (a, b), s in sorted(orbit.items()):
        c.point((a, b), r=2.2)
        c.label((a, b), "+" if s > 0 else "-", pos="above left", size="scriptsize", halo=True, gap=3.5)
    c.label((AMAX + 0.7, -0.6), "a", pos="center", size="scriptsize", color="muted")
    c.label((-0.6, BMAX + 0.4), "b", pos="center", size="scriptsize", color="muted")
