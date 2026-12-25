"""A9, Chapter 11, fig:hwm-27. The weights of the module L(2, 2) of sl_3 with their multiplicities.

The program computes the multiplicities with the alternating sum of values of the partition function over the Weyl group,
and checks the symmetry, the 19 weights, the values 1, 2, 3 on the three shells and the dimension 27.
"""

import math
from collections import Counter
from itertools import permutations

from mhb.figlib import FULL, figure, tint

EPS = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in (30, 150, 270)]
S = 0.62
TOP, RHO = (4, 2, 0), (2, 1, 0)      # 2 omega_1 + 2 omega_2 and rho, with all weights of coordinate sum 6 and 3


def partition(g):
    a, b = g[0], g[0] + g[1]         # g = a alpha_1 + b alpha_2
    return min(a, b) + 1 if min(a, b) >= 0 else 0


def sign(s):
    return (-1) ** sum(s[i] > s[j] for i in range(3) for j in range(i + 1, 3))


def multiplicity(mu):
    shifted = tuple(t + r for t, r in zip(TOP, RHO))
    return sum(sign(s) * partition(tuple(shifted[s[i]] - mu[i] - RHO[i] for i in range(3))) for s in permutations(range(3)))


MULT = {}
for x in range(-3, 8):
    for y in range(-3, 8):
        mu = (x, y, 6 - x - y)
        if multiplicity(mu):
            MULT[mu] = multiplicity(mu)
assert len(MULT) == 19 and sum(MULT.values()) == 27 and Counter(MULT.values()) == {1: 12, 2: 6, 3: 1}
assert all(MULT[tuple(mu[i] for i in s)] == m for mu, m in MULT.items() for s in permutations(range(3)))
NAMES = {(4, 2, 0): "(2, 2)", (4, 1, 1): "(3, 0)", (3, 3, 0): "(0, 3)", (3, 2, 1): "(1, 1)"}
ALT = ("Nineteen weights of sl_3 on a triangular grid. Twelve weights with multiplicity 1 lie on the outer hexagon, six "
       "with multiplicity 2 on the inner hexagon, and the center has multiplicity 3. The dominant weights (2, 2), (3, 0), "
       "(0, 3) and (1, 1) have their names. The center is (0, 0).")


def at(w):
    return tuple(S * sum(k * e[i] for k, e in zip(w, EPS)) for i in (0, 1))


def hexagon(m):
    """The corners of the shell of multiplicity m, counterclockwise."""
    pts = [at(w) for w in MULT if MULT[w] == m]
    far = max(math.hypot(*p) for p in pts)
    return sorted((p for p in pts if math.hypot(*p) > far - 1e-9), key=lambda p: math.atan2(p[1], p[0]))


@figure("a9-hwm-27", size=(FULL, 3.6), alt=ALT)
def module(c):
    assert len(hexagon(1)) == len(hexagon(2)) == 6
    c.polygon(hexagon(1), fill=tint("accent", 0.92), color="muted", width=0.5)
    c.polygon(hexagon(2), fill=tint("accent", 0.8), color="muted", width=0.5)
    for w, m in MULT.items():
        c.circle(at(w), 0.17, fill="white", color="accent" if w in NAMES or m == 3 else "ink", width=0.8)
        c.label(at(w), str(m), pos="center", size="footnotesize")
    for w, name in NAMES.items():
        c.label(at(w), name, pos="above" if w == (3, 3, 0) else "right", size="footnotesize", gap=13, color="accent")
    c.label(at((2, 2, 2)), "(0, 0)", pos="below", size="footnotesize", gap=13, color="accent")
