"""A20, Chapter 8, fig:macd-a2. The points rho + 3 beta of sl3 for the beta in the root lattice with n(beta) <= 9,
marked with d(3 beta). Coordinates: alpha_1 = (sqrt 2, 0), alpha_2 = (-sqrt 2/2, sqrt 6/2), so |alpha|^2 = 2, and
mu = x w_1 + y w_2 with w_1 = (sqrt 2/2, sqrt 6/6), w_2 = (0, sqrt 6/3). Checked: the twelve terms and their values,
that the sum of d q^n is phi(q)^8 up to q^9, that no point lies on a wall, and that the sign of d is the sign of
the chamber. The walls are lines through 0 that end on the edge of the box."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure  # noqa: E402

N = 9
terms = []
for a in range(-6, 7):
    for b in range(-6, 7):
        x, y = 1 + 3 * (2 * a - b), 1 + 3 * (2 * b - a)
        q = x * x + x * y + y * y - 3
        assert q % 9 == 0
        if q // 9 <= N:
            terms.append((q // 9, (a, b), (x, y), x * y * (x + y) // 2))
terms.sort()
assert [(t[0], t[3]) for t in terms] == [(0, 1), (1, -8), (2, 10), (2, 10), (4, -35), (4, -35), (5, 64), (6, 28),
                                        (6, 28), (8, -125), (9, -80), (9, -80)]
phi = [1] + [0] * N
for n in range(1, N + 1):
    for k in range(N, n - 1, -1):
        phi[k] -= phi[k - n]
p8 = [1] + [0] * N
for _ in range(8):
    p8 = [sum(p8[i] * phi[k - i] for i in range(k + 1)) for k in range(N + 1)]
s = [0] * (N + 1)
for n, _, _, d in terms:
    s[n] += d
assert s == p8 == [1, -8, 20, 0, -70, 64, 56, 0, -125, -160]

R2, R6 = math.sqrt(2), math.sqrt(6)


def pt(x, y):
    return (x * R2 / 2, x * R6 / 6 + y * R6 / 3)


for n, _, (x, y), d in terms:
    assert x != 0 and y != 0 and x + y != 0           # no wall
    # the sign of the chamber: + for the rotations, - for the reflections
    u, v = pt(x, y)
    ang = math.degrees(math.atan2(v, u)) % 360
    sector = int(((ang - 30) % 360) // 60)              # sector 0 is the fundamental chamber (30 to 90 degrees)
    assert (d > 0) == (sector % 2 == 0)

L = 8.0
T = L / math.sqrt(3)
WALLS = [((0, -L), (0, L)), ((-L, -T), (L, T)), ((-L, T), (L, -T))]

ALT = ("A square plane with three lines through the centre at 90, 30 and 150 degrees: the walls. Twelve points, each "
       "marked with a number: 1 near the centre in the upper sector, -8 opposite it, 10 and 10, -35 and -35, 64, 28 "
       "and 28, -125, -80 and -80 further out. Filled points with positive numbers lie in every other sector, and "
       "hollow points with negative numbers lie in the sectors between them.")


@figure("a20-macd-a2", size=(FULL, 3.4), panels=1, aspect="equal", alt=ALT)
def draw(c):
    c.view(-L - 0.6, L + 0.6, -L - 0.6, L + 0.6)
    for p0, p1 in WALLS:
        c.segment(p0, p1, color="muted", width=0.6)
    for n, _, (x, y), d in terms:
        p = pt(x, y)
        c.point(p, r=2.2, hollow=(d < 0))
        pos = "right" if p[0] >= 0 else "left"
        if (x, y) == (4, -5):
            pos = "below right"   # keeps the label off the wall above it
        c.label(p, str(d), pos=pos, size="scriptsize", halo=True)
