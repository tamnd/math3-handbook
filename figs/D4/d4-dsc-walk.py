"""D4, Chapter 10, fig:dsc-walk. A path of the simple walk of alg:dsc-walk in the square.

The system has n = 2 points and the one set S = {1, 2}; the polytope is the square [-1, 1]^2 cut by the strip |x_1 +
x_2| <= b. The walk starts at 0 with b = delta = 1/2 and takes Gaussian steps of size gamma = 0.1 from
random.Random(4) (gauss(0, 1) for each coordinate), each projected to the space orthogonal to the frozen coordinates
and to the tight set, and cut short at the boundary, as Walk in examples/D4/discrepancy does. A point freezes at +1
or -1, and the set is tight when |x_1 + x_2| = b. At a vertex of the polytope the bound rises by delta and the set is
no longer tight. The program checks that the walk ends at a corner of the square, that every point of the path lies
in the square and in the strip of its time, and that the number of steps, the final bound and the end point are those
of the caption.
"""

import random
from math import copysign, sqrt

from mhb.figlib import FULL, figure

N, DELTA, GAMMA = 2, 0.5, 0.1
SETS = [[0, 1]]
rng = random.Random(4)
x = [0.0, 0.0]
frozen, tight = [False, False], [False]
bound = DELTA
basis = []


def dot(a, b):
    return sum(p * q for p, q in zip(a, b))


def add(v):
    for _ in range(2):
        for q in basis:
            d = dot(q, v)
            v = [a - d * b for a, b in zip(v, q)]
    nv = sqrt(dot(v, v))
    if nv > 1e-9:
        basis.append([a / nv for a in v])


PATH, BOUNDS = [tuple(x)], [bound]
RISES = 0
for step in range(10000):
    if all(frozen):
        break
    if len(basis) == N:
        bound += DELTA
        RISES += 1
        tight = [False]
        basis = []
        for j in range(N):
            if frozen[j]:
                add([1.0 if k == j else 0.0 for k in range(N)])
    u = [rng.gauss(0, 1) for _ in range(N)]
    for q in basis:
        d = dot(q, u)
        u = [a - d * b for a, b in zip(u, q)]
    u = [GAMMA * a for a in u]
    tau = 1.0
    for j in range(N):
        if not frozen[j] and u[j] != 0:
            tau = min(tau, (copysign(1, u[j]) - x[j]) / u[j])
    for i, s in enumerate(SETS):
        d = sum(u[j] for j in s)
        if not tight[i] and d != 0:
            tau = min(tau, (copysign(bound, d) - sum(x[j] for j in s)) / d)
    x = [a + tau * b for a, b in zip(x, u)]
    for j in range(N):
        if not frozen[j] and abs(x[j]) >= 1 - 1e-9:
            x[j] = copysign(1, x[j])
            frozen[j] = True
            add([1.0 if k == j else 0.0 for k in range(N)])
    for i, s in enumerate(SETS):
        if not tight[i] and abs(sum(x[j] for j in s)) >= bound - 1e-9:
            tight[i] = True
            add([1.0 if j in s else 0.0 for j in range(N)])
    PATH.append(tuple(x))
    BOUNDS.append(bound)
STEPS = len(PATH) - 1
END = tuple(int(v) for v in x)
assert all(frozen) and all(abs(v) == 1 for v in x)
assert all(abs(p) <= 1 + 1e-9 and abs(q) <= 1 + 1e-9 and abs(p + q) <= b + 1e-9 for (p, q), b in zip(PATH, BOUNDS))
assert (STEPS, bound, END, RISES) == (92, 1.0, (1, -1), 1), (STEPS, bound, END, RISES)

ALT = ("A square with corners at plus and minus 1, crossed by a shaded diagonal strip around the line x_1 + x_2 = 0. "
       "A wider and lighter strip, |x_1 + x_2| at most 1, lies around it. A path starts at the center and wanders in "
       "small steps to the edge of the inner strip. It runs along that edge to the right side of the square, and then "
       "goes down that side to the corner (1, -1).")


def strip(b):
    return [(-1, 1 - b), (1 - b, -1), (1, -1), (1, b - 1), (b - 1, 1), (-1, 1)]


@figure("d4-dsc-walk", size=(FULL, 2.6), alt=ALT)
def walk(c):
    for b, k in ((2 * DELTA, 0.9), (DELTA, 0.75)):
        c.region(strip(b), color="accent", k=k)
    c.polygon([(-1, -1), (1, -1), (1, 1), (-1, 1)], color="ink", width=0.6)
    c.label((-1, -1), r"(-1, -1)", pos="below left", size="scriptsize")
    c.label((1, 1), r"(1, 1)", pos="above right", size="scriptsize")
    c.label((-0.95, 0.8), r"\lvert x_1 + x_2 \rvert \le \tfrac12", pos="right", size="scriptsize")
    c.polyline(PATH, color="accent", width=0.8)
    c.point(PATH[0], color="ink", r=1.6)
    c.point(PATH[-1], color="accent", r=2.2)
