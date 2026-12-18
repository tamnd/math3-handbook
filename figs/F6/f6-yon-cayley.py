"""F6, Chapter 4, fig:yon-cayley. Cayley's theorem for S_3: each element is a permutation of the six elements.

The group S_3 has s = (1 2) and t = (1 2 3), and its six elements are t^i and s t^i for i = 0, 1, 2. Left
multiplication by s swaps t^i and s t^i; left multiplication by t moves t^i to t^(i+1) and s t^i to s t^(i-1), since
t s = s t^(-1). The program computes the six permutations λ_g of the six elements, checks that g ↦ λ_g is an injective
homomorphism S_3 → S_6, and checks that each λ_g commutes with each right multiplication ρ_k.
"""

import math
from itertools import permutations

from mhb.figlib import FULL, figure

from _f6 import Diagram, Perm

S3 = [Perm(p) for p in permutations((1, 2, 3))]
e, s, t = Perm.identity(3), Perm((2, 1, 3)), Perm((2, 3, 1))
t2 = t * t
assert t * s == s * t2                       # t s = s t^(-1)
NAMES = {e: "e", t: "t", t2: "t^2", s: "s", s * t: "st", s * t2: "st^2"}
assert set(NAMES) == set(S3)


def lam(g):
    return {h: g * h for h in S3}


def rho(k):
    return {h: h * k for h in S3}


for g in S3:
    for h in S3:
        assert all(lam(g * h)[x] == lam(g)[lam(h)[x]] for x in S3)       # a homomorphism
        assert all(lam(g)[rho(h)[x]] == rho(h)[lam(g)[x]] for x in S3)   # λ_g ρ_k = ρ_k λ_g
assert len({tuple(sorted(lam(g).items())) for g in S3}) == 6               # injective
assert all(sorted(lam(g).values()) == sorted(S3) for g in S3)              # each λ_g is a permutation

ALT = ("Two copies of the six elements of S3, with e, t, t squared on an inner triangle and s, s t, s t squared on an "
       "outer triangle. Left: arrows swap each inner element with the outer element next to it. Right: accent arrows "
       "go round the inner triangle one way and round the outer triangle the other way.")

INNER = {e: 90.0, t: 210.0, t2: 330.0}


def place():
    at = {}
    for g, ang in INNER.items():
        a = math.radians(ang)
        at[g] = (0.5 * math.cos(a), 0.5 * math.sin(a))
        at[s * g] = (1.45 * math.cos(a), 1.45 * math.sin(a))
    return at


@figure("f6-yon-cayley", size=(FULL, 2.2), panels=2, alt=ALT)
def cayley(a, b):
    at = place()
    for c, g, col in ((a, s, "ink"), (b, t, "accent")):
        d = Diagram(c)
        for h, p in at.items():
            d.obj(NAMES[h], p, NAMES[h])
        for h in S3:
            gh = g * h
            if gh == h:
                continue
            bend = 0.25 if g == s else 0.0
            d.arr(NAMES[h], NAMES[gh], "", color=col, bend=bend)
    a.caption = r"$h \mapsto s h$"
    b.caption = r"$h \mapsto t h$"
