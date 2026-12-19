"""F6, Chapter 5, fig:lim-coproduct. The disjoint union of sets and the direct sum of abelian groups.

Left: the coproduct in Set. X and Y map into X ⊔ Y by the inclusions i_1, i_2, and two maps f: X → T and g: Y → T
give exactly one map [f, g], dashed. Right: in Ab the direct sum A ⊕ B has the inclusions i_1, i_2 and the
projections p_1, p_2, so it is a product and a coproduct. The program checks the universal property of X ⊔ Y for
X = {a, b}, Y = {1, 2, 3} and every T with at most three elements, and that of Z/2 ⊕ Z/3 for homomorphisms into
Z/n, n ≤ 6. It checks the equations p_1 i_1 = 1, p_2 i_1 = 0, p_1 i_2 = 0, p_2 i_2 = 1 and i_1 p_1 + i_2 p_2 = 1
on Z/2 ⊕ Z/3.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram

X = ("a", "b")
Y = (1, 2, 3)
U = [(1, x) for x in X] + [(2, y) for y in Y]          # the disjoint union, as tagged pairs


def maps(A, B):
    return [dict(zip(A, v)) for v in product(B, repeat=len(A))]


for n in range(4):
    T = tuple(range(n))
    for f in maps(X, T):
        for g in maps(Y, T):
            good = [u for u in maps(U, T) if all(u[(1, x)] == f[x] for x in X) and all(u[(2, y)] == g[y] for y in Y)]
            assert len(good) == 1

# Z/2 ⊕ Z/3 as pairs; a homomorphism Z/m → Z/n is x ↦ c x with m c = 0 mod n.
S = list(product(range(2), range(3)))


def homs(m, n):
    return [c for c in range(n) if (m * c) % n == 0]


def add(s, t):
    return ((s[0] + t[0]) % 2, (s[1] + t[1]) % 3)


for n in range(1, 7):
    # all maps S → Z/n that respect addition, found by testing every map
    H = [u for u in (dict(zip(S, v)) for v in product(range(n), repeat=len(S)))
         if all(u[add(s, t)] == (u[s] + u[t]) % n for s in S for t in S)]
    for c1 in homs(2, n):
        for c2 in homs(3, n):
            good = [u for u in H if all(u[(x, 0)] == c1 * x % n for x in range(2))
                    and all(u[(0, y)] == c2 * y % n for y in range(3))]
            assert len(good) == 1
i1 = {x: (x, 0) for x in range(2)}
i2 = {y: (0, y) for y in range(3)}
p1 = {s: s[0] for s in S}
p2 = {s: s[1] for s in S}
assert all(p1[i1[x]] == x and p2[i1[x]] == 0 for x in range(2))
assert all(p1[i2[y]] == 0 and p2[i2[y]] == y for y in range(3))
assert all(((i1[p1[s]][0] + i2[p2[s]][0]) % 2, (i1[p1[s]][1] + i2[p2[s]][1]) % 3) == s for s in S)

ALT = ("Left: X and Y at the ends of a row with X disjoint union Y in the middle, inclusions i 1 and i 2 into it, "
       "and arrows f and g down to T, with a dashed arrow from the middle down to T. Right: A, A direct sum B and B in "
       "a row, with inclusions i 1, i 2 pointing to the middle and projections p 1, p 2 pointing out.")


@figure("f6-lim-coproduct", size=(FULL, 1.8), panels=2, alt=ALT)
def coproduct(a, b):
    d = Diagram(a)
    d.obj("X", (-1.5, 1.0))
    d.obj("U", (0.0, 1.0), r"X \sqcup Y")
    d.half["U"] = (0.45, d.half["U"][1])
    d.obj("Y", (1.5, 1.0))
    d.obj("T", (0.0, -0.2))
    d.arr("X", "U", "i_1")
    d.arr("Y", "U", "i_2", side="right")
    d.arr("X", "T", "f", side="right")
    d.arr("Y", "T", "g")
    d.arr("U", "T", "[f, g]", dash="dashed", color="accent")
    a.caption = r"the coproduct in $\mathsf{Set}$"
    e = Diagram(b)
    e.obj("A", (-1.6, 0.5))
    e.obj("S", (0.0, 0.5), r"A \oplus B")
    e.half["S"] = (0.45, e.half["S"][1])
    e.obj("B", (1.6, 0.5))
    e.arr("A", "S", "i_1", shift=0.09)
    e.arr("S", "A", "p_1", shift=0.09)
    e.arr("B", "S", "i_2", shift=0.09)
    e.arr("S", "B", "p_2", shift=0.09)
    b.caption = r"the direct sum in $\mathsf{Ab}$"
