"""A4, Chapter 1, fig:rng-subset-ring. The ring of the subsets of {1, 2, 3}, with + the symmetric difference and
the product the intersection.

Left: the eight subsets as the corners of a cube, joined when they differ in one element; the empty set, the zero of
the ring, is at the bottom and {1, 2, 3}, the one, at the top. Middle: A + B for A = {1, 2} and B = {2, 3} is the
shaded part of the two discs, the elements in exactly one of A and B. Right: AB is the shaded lens, the elements in
both. The program checks the associative and distributive laws for all triples of subsets, and that A + A
is empty and AA = A for each subset A.
"""

import itertools
import math

from mhb.figlib import FULL, figure, style, tint

U = (1, 2, 3)
SUBS = [frozenset(s) for k in range(4) for s in itertools.combinations(U, k)]
assert len(SUBS) == 8


def add(a, b):
    return a ^ b


def mul(a, b):
    return a & b


ZERO, ONE = frozenset(), frozenset(U)
for a, b, c in itertools.product(SUBS, repeat=3):
    assert add(add(a, b), c) == add(a, add(b, c)) and mul(mul(a, b), c) == mul(a, mul(b, c))
    assert mul(a, add(b, c)) == add(mul(a, b), mul(a, c))
assert all(add(a, a) == ZERO and mul(a, a) == a and mul(a, ONE) == a for a in SUBS)
A, B = frozenset({1, 2}), frozenset({2, 3})
assert add(A, B) == {1, 3} and mul(A, B) == {2}


def name(s):
    return r"\varnothing" if not s else r"\{" + ",".join(str(x) for x in sorted(s)) + r"\}"


# the corners of the cube in an oblique view: 1 to the left, 2 straight up the page, 3 to the right
DIR = {1: (-1.1, 0.75), 2: (0.0, 0.95), 3: (1.1, 0.75)}


def pos(s):
    return (sum(DIR[x][0] for x in s), sum(DIR[x][1] for x in s))


def arc_pts(cx, r, a0, a1, n=40):
    return [(cx + r * math.cos(math.radians(t)), r * math.sin(math.radians(t)))
            for t in [a0 + (a1 - a0) * k / n for k in range(n + 1)]]


ALT = ("Three panels. Left: eight labelled corners of a cube, the subsets of {1, 2, 3}, from the empty set at the "
       "bottom to {1, 2, 3} at the top, with edges between subsets that differ in one element. Middle: two "
       "overlapping discs A = {1, 2} and B = {2, 3}, with 1 in A only, 3 in B only and 2 in both; the two outer "
       "parts are shaded, the set {1, 3} = A + B. Right: the same discs with only the lens shaded, the set {2} = AB.")


@figure("a4-rng-subset-ring", size=(FULL, 2.3), panels=3, ratios=(1.25, 1, 1), share=False, alt=ALT)
def subsets(h, s, p):
    for a in SUBS:
        for b in SUBS:
            if a < b and len(b - a) == 1:
                h.segment(pos(a), pos(b), color="muted", width=style.CONSTR)
    for a in SUBS:
        h.label(pos(a), name(a), pos="center", size="scriptsize", halo=True)
    h.caption = "the subsets"
    r, d = 1.0, 0.55
    lens = arc_pts(-d, r, -56.6, 56.6) + arc_pts(d, r, 123.4, 236.6)
    left = arc_pts(-d, r, 56.6, 303.4) + arc_pts(d, r, 236.6, 123.4)
    right = arc_pts(d, r, -123.4, 123.4) + arc_pts(-d, r, 56.6, -56.6)
    for c, shaded in [(s, [left, right]), (p, [lens])]:
        for reg in shaded:
            c.path(reg, closed=True, color=None, fill=tint("accent", 0.6))
        c.circle((-d, 0), r, color="ink", width=style.VECTOR)
        c.circle((d, 0), r, color="ink", width=style.VECTOR)
        c.label((-d - 0.95, 0.95), "A", pos="center", size="footnotesize")
        c.label((d + 0.95, 0.95), "B", pos="center", size="footnotesize")
        for x, k in [(-d - 0.45, 1), (0.0, 2), (d + 0.45, 3)]:
            c.label((x, 0), str(k), pos="center", size="footnotesize")
    s.caption = r"$A + B = \{1, 3\}$"
    p.caption = r"$AB = \{2\}$"
