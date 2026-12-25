"""N10, Chapter 8, fig:symb-cat-markov. The Markov partition of the cat map A = (2 1; 1 1) of the torus into two
rectangles, after Adler and Weiss.

Let phi be the golden ratio, N = sqrt(phi^2 + 1), u = (phi, 1)/N the unstable and v = (-1, phi)/N the stable unit
eigenvector of A, with the eigenvalues phi^2 and phi^-2. R_1 is the square with the corner 0 and the sides
(phi/N) u and (phi/N) v, and R_2 the square with the corner (phi/N) v and the sides (1/N) u and (1/N) v. (a) R_1 and
R_2 in the plane with the unit square: together they form a fundamental domain of Z^2. (b) The images A(R_1) and
A(R_2), long thin rectangles along u, over the tiling of the plane by the translates of R_1 and R_2: A(R_1)
crosses two translates of R_1 and one of R_2, and A(R_2) one of each, from side to side.

The program checks the areas, that every one of 4000 random points of the plane lies in exactly one translate of
R_1 or R_2, and the crossings, by following the middle line of each image along u.
"""

import math
import random

from n10symb import PHI

from mhb.figlib import FULL, figure, style

N = math.sqrt(PHI ** 2 + 1)
U = (PHI / N, 1 / N)
S = (-1 / N, PHI / N)
A = ((2, 1), (1, 1))


def comb(p, x, y):
    return (p[0] + x * U[0] + y * S[0], p[1] + x * U[1] + y * S[1])


def apply(p):
    return (A[0][0] * p[0] + A[0][1] * p[1], A[1][0] * p[0] + A[1][1] * p[1])


R1 = [comb((0, 0), x, y) for x, y in ((0, 0), (PHI / N, 0), (PHI / N, PHI / N), (0, PHI / N))]
C2 = comb((0, 0), 0, PHI / N)
R2 = [comb(C2, x, y) for x, y in ((0, 0), (1 / N, 0), (1 / N, 1 / N), (0, 1 / N))]
RECTS = [((0, 0), PHI / N), (C2, 1 / N)]
assert abs((PHI / N) ** 2 + (1 / N) ** 2 - 1) < 1e-12
assert max(abs(R2[2][0]), abs(R2[2][1] - 1)) < 1e-12 or max(abs(R2[1][0]), abs(R2[1][1] - 1)) < 1e-12
assert abs(apply(U)[0] - PHI ** 2 * U[0]) < 1e-12 and abs(apply(S)[1] - PHI ** -2 * S[1]) < 1e-12


def locate(p):
    """The rectangles k and the lattice vectors m with p in m + R_k."""
    out = []
    for m0 in range(-4, 5):
        for m1 in range(-4, 5):
            q = (p[0] - m0, p[1] - m1)
            for k, (c, side) in enumerate(RECTS):
                d = (q[0] - c[0], q[1] - c[1])
                x, y = d[0] * U[0] + d[1] * U[1], d[0] * S[0] + d[1] * S[1]
                if -1e-12 <= x <= side + 1e-12 and -1e-12 <= y <= side + 1e-12:
                    out.append((k, m0, m1))
    return out


rng = random.Random(3)
for _ in range(4000):
    assert len(locate((rng.uniform(-1, 2), rng.uniform(-1, 2)))) == 1


def crossings(k):
    c, side = RECTS[k]
    mid = comb(c, 0, side / 2)
    a0, a1 = apply(mid), apply(comb(c, side, side / 2))
    runs = []
    for i in range(1, 4000):
        t = i / 4000
        where = locate((a0[0] + t * (a1[0] - a0[0]), a0[1] + t * (a1[1] - a0[1])))
        assert len(where) == 1
        if not runs or runs[-1] != where[0]:
            runs.append(where[0])
    return sorted(r[0] for r in runs)


assert crossings(0) == [0, 0, 1] and crossings(1) == [0, 1]
IMAGES = [[apply(p) for p in R1], [apply(p) for p in R2]]

ALT = ("Two panels. Left: a dashed unit square with dots at its corners; a large tilted square standing on the "
       "origin, labelled R1, and on its upper left side a smaller tilted square, labelled R2, whose right corner is "
       "the point (0, 1). Right: the same two squares and their neighbours in a tiling of the plane by tilted "
       "squares of the two sizes, with two long thin shaded rectangles across them, sloping gently upwards.")


@figure("n10-symb-cat-markov", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def cat_markov(a, b):
    a.view(-1.0, 1.4, -0.2, 1.6)
    a.path([(0, 0), (1, 0), (1, 1), (0, 1)], color="muted", width=style.CTRL, dash="dashed", closed=True)
    for k, r in enumerate((R1, R2)):
        a.region(r, color="accent", k=0.8 if k == 0 else 0.6, edge="ink", width=style.VECTOR)
        cx, cy = sum(p[0] for p in r) / 4, sum(p[1] for p in r) / 4
        a.label((cx, cy), f"R_{k + 1}", pos="center", size="footnotesize")
    for p in ((0, 0), (1, 0), (1, 1), (0, 1)):
        a.point(p, r=1.3)
    a.arrow((0, 0), (0.45 * U[0], 0.45 * U[1]), color="accent", label="u", pos="below right")
    a.arrow((0, 0), (0.3 * S[0], 0.3 * S[1]), color="accent", label="v", pos="below left")
    b.view(-1.0, 2.2, -0.4, 1.9)
    for m0 in range(-2, 4):
        for m1 in range(-2, 4):
            for k, r in enumerate((R1, R2)):
                q = [(x + m0, y + m1) for x, y in r]
                if all(-1.4 < x < 2.6 and -0.8 < y < 2.3 for x, y in q):
                    b.path(q, color="muted" if (m0, m1) != (0, 0) else "ink", width=style.CONSTR
                           if (m0, m1) != (0, 0) else style.VECTOR, closed=True)
    for k, img in enumerate(IMAGES):
        b.region(img, color="accent", k=0.5 if k == 0 else 0.7, edge="accent", width=style.VECTOR)
        top = max(img, key=lambda p: (round(p[1], 6), p[0]))
        b.label(top, f"A(R_{k + 1})", pos="above right" if k == 0 else "above", size="scriptsize",
                color="accent", halo=k == 1)
    for k, r in enumerate((R1, R2)):
        b.label((sum(p[0] for p in r) / 4, sum(p[1] for p in r) / 4), f"R_{k + 1}", pos="center",
                size="scriptsize")
