"""G17, Chapter 3, fig:grow-harmonic.

(a) The values of the harmonic function pq on Z^2 near 0. (b) The harmonic function on the ball B(10) of Z^2 with the
values 1, 0, -1 on the sphere of radius 10 for q > 0, q = 0, q < 0. The program solves the linear system, and it checks
the mean values and the symmetry.
"""

import numpy as np

from mhb.figlib import FULL, figure, tint

NEXT = [(1, 0), (-1, 0), (0, 1), (0, -1)]
N = 10
BALL = [(p, q) for p in range(-N, N + 1) for q in range(-N, N + 1) if abs(p) + abs(q) <= N]
INNER = [x for x in BALL if abs(x[0]) + abs(x[1]) < N]
PLACE = {x: i for i, x in enumerate(INNER)}
A, RHS = np.eye(len(INNER)), np.zeros(len(INNER))
for (p, q), i in PLACE.items():
    for s, t in NEXT:
        y = (p + s, q + t)
        if y in PLACE:
            A[i, PLACE[y]] -= 0.25
        else:
            RHS[i] += 0.25 * np.sign(y[1])
SOL = np.linalg.solve(A, RHS)
F = {x: float(SOL[PLACE[x]]) if x in PLACE else float(np.sign(x[1])) for x in BALL}
assert len(BALL) == 221 and len(INNER) == 181
assert all(abs(F[p, q] + F[p, -q]) < 1e-9 for p, q in BALL)
assert all(abs(F[p, q] - sum(F[p + s, q + t] for s, t in NEXT) / 4) < 1e-9 for p, q in INNER)
assert all(0 < F[p, q] <= 1 for p, q in BALL if q > 0)
AT = (2, 1)
assert sorted((AT[0] + s) * (AT[1] + t) for s, t in NEXT) == [0, 1, 3, 4] and AT[0] * AT[1] == 2
ALT = ("On the left a grid of numbers p times q, with 0 on both axes. The point with the value 2 and its four "
       "neighbours 3, 1, 4 and 0 are marked. On the right a square of dots that stands on a corner. The upper half is "
       "blue, the lower half is red, and the dots become smaller towards the horizontal middle line.")


@figure("g17-grow-harmonic", size=(FULL, 2.55), panels=2, share=False, ratios=(1.1, 1), alt=ALT)
def harmonic(a, b):
    a.view(-3.5, 3.5, -3.0, 3.0)
    for p in range(-3, 4):
        a.path([(p, -2.5), (p, 2.5)], color="light", width=0.5)
    for q in range(-2, 3):
        a.path([(-3.45, q), (3.45, q)], color="light", width=0.5)
    for s, t in NEXT:
        a.path([AT, (AT[0] + s, AT[1] + t)], color="series1", width=1.4)
    for p in range(-3, 4):
        for q in range(-2, 3):
            near = abs(p - AT[0]) + abs(q - AT[1]) <= 1
            a.circle((p, q), 0.3, color="series1" if near else None, width=1.0,
                     fill=tint("series1", 0.8) if (p, q) == AT else "white")
            a.label((p, q), str(p * q), pos="center", size="footnotesize", gap=0)
    b.view(-N - 0.6, N + 0.6, -N - 0.6, N + 0.6)
    b.path([(-N, 0), (N, 0)], color="light", width=0.6)
    for x, f in F.items():
        zero = abs(f) < 1e-9
        b.scatter([x], color="muted" if zero else "series1" if f > 0 else "series5",
                  r=0.7 if zero else 0.9 + 2.3 * abs(f))
