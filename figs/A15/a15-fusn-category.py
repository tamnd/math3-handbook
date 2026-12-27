"""A15, Chapter 5, fig:fusn-category. The subgroups of P = D_4 up to conjugation in S_4, with the orders of their automorphism groups in the fusion system."""

from itertools import combinations, permutations

from mhb.figlib import WIDE, figure, tint


def mul(p, q):
    return tuple(p[i] for i in q)


def inv(p):
    return tuple(sorted(range(4), key=lambda i: p[i]))


def closure(gens):
    seen = {(0, 1, 2, 3)}
    todo = list(seen)
    while todo:
        g = todo.pop()
        for h in gens:
            if mul(g, h) not in seen:
                seen.add(mul(g, h))
                todo.append(mul(g, h))
    return frozenset(seen)


G = list(permutations(range(4)))
r, s = (1, 2, 3, 0), (2, 1, 0, 3)
P = closure([r, s])
SUBS = {closure(t) for t in combinations(sorted(P), 2)} | {closure([])}
assert len(P) == 8 and len(SUBS) == 10


def conj(g, A):
    return frozenset(mul(g, mul(x, inv(g))) for x in A)


CLASSES = {frozenset(B for B in SUBS if any(conj(g, A) == B for g in G)) for A in SUBS}
assert len(CLASSES) == 7


def cls(A):
    return next(C for C in CLASSES if A in C)


def aut(A):
    N = [g for g in G if conj(g, A) == A]
    return len({tuple(mul(g, mul(x, inv(g))) for x in sorted(A)) for g in N})


r2, rs, r2s, r3s = mul(r, r), mul(r, s), mul(mul(r, r), s), mul(r, mul(r, mul(r, s)))
NODE = {"P": (P, (0, 3.9), "P", 1.0), "V": (closure([r2, rs]), (-3.0, 2.6), "V", 1.0), "R": (closure([r]), (0, 2.6), r"\langle r \rangle", 1.0),
        "U": (closure([r2, s]), (3.0, 2.6), "U", 1.0),
        "z": (closure([r2]), (-1.5, 1.3), r"\langle r^2 \rangle,\ \langle rs \rangle,\ \langle r^3s \rangle", 2.05),
        "s": (closure([s]), (3.0, 1.3), r"\langle s \rangle,\ \langle r^2s \rangle", 1.4), "1": (closure([]), (0, 0), "1", 1.0)}
ORD = {k: aut(A) for k, (A, _, _, _) in NODE.items()}
assert ORD == {"P": 4, "V": 6, "R": 2, "U": 2, "z": 1, "s": 1, "1": 1}
assert cls(NODE["z"][0]) == {closure([r2]), closure([rs]), closure([r3s])} and cls(NODE["s"][0]) == {closure([s]), closure([r2s])}


def below(a, b):
    return any(A < B for A in cls(NODE[a][0]) for B in cls(NODE[b][0]))


EDGES = [(a, b) for a in NODE for b in NODE if below(a, b) and not any(below(a, m) and below(m, b) for m in NODE)]
assert set(EDGES) == {("1", "z"), ("1", "s"), ("z", "V"), ("z", "R"), ("z", "U"), ("s", "U"), ("V", "P"), ("R", "P"), ("U", "P")}
ALT = ("A diagram with seven boxes in four rows. Top: P with the number 4. Second row: V with 6 in a filled box, the group of r with 2, U with 2. Third row: one box with the groups "
       "of r squared, rs and r cubed s with the number 1, and one box with the groups of s and r squared s with the number 1. Bottom: the trivial group with 1. Lines join 1 to both "
       "boxes of the third row, the first box to V, to the group of r and to U, the second box to U only, and the three groups of the second row to P.")


@figure("a15-fusn-category", size=(WIDE, 3.2), alt=ALT)
def category(c):
    for a, b in EDGES:
        (x, y), (u, v) = NODE[a][1], NODE[b][1]
        c.segment((x, y + 0.33), (u, v - 0.33), color="muted", width=0.9)
    for k, (A, (x, y), t, w) in NODE.items():
        c.rounded_rect(x - w, y - 0.33, x + w, y + 0.33, 0.12, color="accent" if k == "V" else "ink", width=1.6 if k == "V" else 0.8,
                       fill=tint("accent", 0.75) if k == "V" else "white")
        c.label((x - 0.25, y), t, pos="center", size="small")
        c.label((x + w - 0.1, y), str(ORD[k]), pos="left", size="small", color="accent", gap=0.5)
