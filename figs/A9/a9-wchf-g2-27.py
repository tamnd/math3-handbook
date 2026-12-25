"""A9, Chapter 12, fig:wchf-g2-27. The weights of the module L(2, 0) of G_2 with their multiplicities.

The program computes the multiplicities with Kostant's formula over the Weyl group of order 12, and checks the 19 weights and
the dimension 27.
"""

import math
from functools import lru_cache

from mhb.figlib import FULL, figure, tint

A = ((2, -1), (-3, 2))               # <alpha_i, alpha_j>, with alpha_1 short
POS = ((1, 0), (0, 1), (1, 1), (2, 1), (3, 1), (3, 2))
RHO = (5, 3)
S = 0.78
V1, V2 = (S, 0.0), (-1.5 * S, S * math.sqrt(3) / 2)


def refl(i, v):
    p = v[0] * A[0][i] + v[1] * A[1][i]
    return (v[0] - p, v[1]) if i == 0 else (v[0], v[1] - p)


@lru_cache(None)
def partition(x, y, k=0):
    if min(x, y) < 0:
        return 0
    if k == len(POS):
        return int(x == y == 0)
    a, b = POS[k]
    return partition(x, y, k + 1) + partition(x - a, y - b, k)


def orbit(v):
    seen = {v: 1}
    todo = [v]
    while todo:
        u = todo.pop()
        for i in (0, 1):
            w = refl(i, u)
            if w not in seen:
                seen[w] = -seen[u]
                todo.append(w)
    return seen


TOP = (4, 2)                         # 2 omega_1
PTS = orbit((TOP[0] + RHO[0], TOP[1] + RHO[1]))
assert len(PTS) == 12
MULT = {}
for x in range(-12, 13):
    for y in range(-8, 9):
        m = sum(e * partition(p[0] - x - RHO[0], p[1] - y - RHO[1]) for p, e in PTS.items())
        if m:
            MULT[x, y] = m
SHORT, LONG = set(orbit((2, 1))), set(orbit((3, 2)))
DOUBLE = {(2 * x, 2 * y) for x, y in SHORT}
assert len(MULT) == 19 and sum(MULT.values()) == 27 and set(MULT) == SHORT | LONG | DOUBLE | {(0, 0)}
assert {MULT[w] for w in DOUBLE | LONG} == {1} and {MULT[w] for w in SHORT} == {2} and MULT[0, 0] == 3
ALT = ("Nineteen weights of G_2 in the plane. Six with multiplicity 1 are the corners of a large hexagon, and six long roots "
       "with multiplicity 1 are the middles of its sides. Six short roots with multiplicity 2 form a hexagon of half the size, "
       "and the center has multiplicity 3. The dominant weights 2 omega_1, omega_2 and omega_1 have their names.")


def at(r):
    return r[0] * V1[0] + r[1] * V2[0], r[0] * V1[1] + r[1] * V2[1]


def ring(s):
    return [at(r) for r in sorted(s, key=lambda r: math.atan2(at(r)[1], at(r)[0]))]


@figure("a9-wchf-g2-27", size=(FULL, 3.6), alt=ALT)
def module(c):
    c.polygon(ring(DOUBLE), fill=tint("accent", 0.93), color="muted", width=0.5)
    c.polygon(ring(SHORT), fill=tint("accent", 0.82), color="muted", width=0.5)
    names = {(4, 2): r"2\omega_1", (3, 2): r"\omega_2", (2, 1): r"\omega_1"}
    for w, m in MULT.items():
        c.circle(at(w), 0.15, fill="white", color="accent" if w in names or w == (0, 0) else "ink", width=1.3 if w in names or w == (0, 0) else 0.8)
        c.label(at(w), str(m), pos="center", size="footnotesize")
    for w, n in names.items():
        c.label(at(w), n, pos="above" if w == (3, 2) else "right", size="footnotesize", gap=12, color="accent")
