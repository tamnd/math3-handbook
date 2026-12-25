"""A9, Chapter 12, fig:wchf-alternating-sum. The numerator of the character formula for L(1, 1) of sl_3.

The program computes the six points w(lambda + rho) with their signs, checks that they are the doubled roots, that the signs
alternate around the hexagon, and that the numerator is the denominator times the character of the adjoint module.
"""

import math
from collections import Counter
from itertools import permutations

from mhb.figlib import FULL, figure, tint

EPS = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in (30, 150, 270)]
S = 0.62
RHO = (1, 0, -1)


def sign(s):
    return (-1) ** sum(s[i] > s[j] for i in range(3) for j in range(i + 1, 3))


def alternating(v):
    return {tuple(v[i] for i in s): sign(s) for s in permutations(range(3))}


TOP = alternating((2, 0, -2))
LOW = alternating(RHO)
ROOTS = set(LOW)
CH = Counter({r: 1 for r in ROOTS})
CH[0, 0, 0] = 2
PROD = Counter()
for u, a in LOW.items():
    for v, b in CH.items():
        PROD[tuple(x + y for x, y in zip(u, v))] += a * b
assert {k: v for k, v in PROD.items() if v} == TOP and set(TOP) == {tuple(2 * x for x in r) for r in ROOTS}


def at(w):
    return tuple(S * sum(k * e[i] for k, e in zip(w, EPS)) for i in (0, 1))


RING = sorted(TOP, key=lambda w: math.atan2(at(w)[1], at(w)[0]))
assert all(TOP[RING[i]] == -TOP[RING[i - 1]] for i in range(6))


def refl(i, v):
    v = list(v)
    v[i - 1], v[i] = v[i], v[i - 1]
    return tuple(v)


T = (2, 0, -2)
WORDS = {T: "2\\rho", refl(1, T): "2s_1\\rho", refl(2, T): "2s_2\\rho", refl(1, refl(2, T)): "2s_1s_2\\rho",
         refl(2, refl(1, T)): "2s_2s_1\\rho", refl(1, refl(2, refl(1, T))): "2w_0\\rho"}
ALT = ("A regular hexagon with a large circle at each corner. The corners are the doubled roots of sl_3. Plus and minus signs "
       "alternate around it, with plus at 2 rho, the corner up and to the right. Seven small dots inside are the six roots "
       "and 0, the weights of L(1, 1).")


@figure("a9-wchf-alternating-sum", size=(FULL, 3.6), alt=ALT)
def numerator(c):
    c.polygon([at(w) for w in RING], fill=tint("accent", 0.93), color="muted", width=0.5)
    for r in list(ROOTS) + [(0, 0, 0)]:
        c.circle(at(r), 0.05, fill="ink", color="ink", width=0.5)
    for w, e in TOP.items():
        x, y = at(w)
        c.circle((x, y), 0.18, fill="white", color="accent" if e > 0 else "ink", width=1.2)
        c.label((x, y), "+" if e > 0 else "-", pos="center", size="small", color="accent" if e > 0 else "ink")
        side = "right" if x > 0.1 else "left" if x < -0.1 else ("above" if y > 0 else "below")
        c.label((x, y), WORDS[w], pos=side, size="footnotesize", gap=14)
    c.label((0, 0), "0", pos="below", size="footnotesize", gap=5)
