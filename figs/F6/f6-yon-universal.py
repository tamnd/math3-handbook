"""F6, Chapter 4, fig:yon-universal. Four universal properties as one triangle.

In each triangle the top arrow is the universal element a, the slanted arrow is a test element y, and the dashed
arrow is the one morphism f with F(f)(a) = y. From left to right: the free group on S, the quotient ring R/I, the
tensor product V ⊗ W, and a quotient space Y of X. The program checks each property on small data.

1. Free group: s ↦ (1 2) and t ↦ (1 2 3) in S_3. The map from the reduced words of length at most 3 in s, t and their
   inverses to S_3 respects products: the reduced product of u and v goes to the product of the images.
2. Quotient ring: for each n ≤ 6, the maps Z/6 → Z/n that respect 1, sums and products are found by a search; there
   is one exactly when n divides 6, which is when the one homomorphism Z → Z/n sends 6 to 0.
3. Tensor product: of the 2^16 maps F_2^2 × F_2^2 → F_2, exactly 16 are bilinear, and each is
   (v, w) ↦ λ(v ⊗ w) for exactly one linear form λ on F_2^4, with v ⊗ w = (v_i w_j).
4. Quotient space: for each of the 355 topologies on X = {1, 2, 3, 4}, with q gluing 3 and 4, the continuous maps
   from the quotient Y to the Sierpiński space S match, by g ↦ g ∘ q, the continuous maps X → S that are constant on
   {3, 4}.
"""

from itertools import combinations, product

from mhb.figlib import FULL, figure

from _f6 import Diagram, Perm

# 1. The free group on s, t, mapped to S_3.
IMG = {"s": Perm((2, 1, 3)), "t": Perm((2, 3, 1))}
IMG["S"], IMG["T"] = IMG["s"].inv(), IMG["t"].inv()
INV = {"s": "S", "S": "s", "t": "T", "T": "t"}


def reduce(w):
    out = []
    for c in w:
        if out and out[-1] == INV[c]:
            out.pop()
        else:
            out.append(c)
    return tuple(out)


def phi(w):
    p = Perm.identity(3)
    for c in w:
        p = p * IMG[c]
    return p


words = [()]
for n in range(1, 4):
    words += [w for w in product("sStT", repeat=n) if reduce(w) == w]
assert len(words) == 1 + 4 + 12 + 36
for u in words:
    for v in words:
        assert phi(reduce(u + v)) == phi(u) * phi(v)

# 2. Ring homomorphisms Z/6 → Z/n.
for n in range(1, 7):
    homs = [f for f in product(range(n), repeat=6)
            if f[1] == 1 % n and all(f[(i + j) % 6] == (f[i] + f[j]) % n and f[(i * j) % 6] == (f[i] * f[j]) % n
                                     for i in range(6) for j in range(6))]
    assert len(homs) == (1 if 6 % n == 0 else 0)

# 3. Bilinear maps F_2^2 × F_2^2 → F_2.
V = list(product((0, 1), repeat=2))
pairs = [(v, w) for v in V for w in V]


def add(v, w):
    return tuple((a + b) % 2 for a, b in zip(v, w))


def bilinear(b):
    return all(b[(add(v, v2), w)] == (b[(v, w)] + b[(v2, w)]) % 2 and b[(w, add(v, v2))] == (b[(w, v)] + b[(w, v2)]) % 2
               for v in V for v2 in V for w in V)


bil = [b for b in (dict(zip(pairs, vals)) for vals in product((0, 1), repeat=16)) if bilinear(b)]
assert len(bil) == 16
forms = list(product((0, 1), repeat=4))
for b in bil:
    match = [lam for lam in forms
             if all(b[(v, w)] == sum(l * v[i] * w[j] for l, (i, j) in zip(lam, product(range(2), repeat=2))) % 2
                    for v, w in pairs)]
    assert len(match) == 1

# 4. Quotient spaces and maps to the Sierpiński space.
X = (1, 2, 3, 4)
q = {1: 1, 2: 2, 3: 3, 4: 3}
Y = (1, 2, 3)
subsX = [frozenset(c) for k in range(5) for c in combinations(X, k)]
inner = [s for s in subsX if 0 < len(s) < 4]


def closed_under(T):
    return all(u | v in T and u & v in T for u in T for v in T)


tops = []
for k in range(len(inner) + 1):
    for c in combinations(inner, k):
        T = set(c) | {frozenset(), frozenset(X)}
        if closed_under(T):
            tops.append(T)
assert len(tops) == 355
for T in tops:
    TY = {frozenset(c) for k in range(4) for c in combinations(Y, k)
          if frozenset(x for x in X if q[x] in c) in T}             # the quotient topology
    gY = [g for g in product((0, 1), repeat=3) if frozenset(y for y in Y if g[y - 1] == 1) in TY]
    gX = [g for g in product((0, 1), repeat=4)
          if g[2] == g[3] and frozenset(x for x in X if g[x - 1] == 1) in T]
    assert sorted(tuple(g[q[x] - 1] for x in X) for g in gY) == sorted(gX)

ALT = ("Four triangles side by side. Each has a top arrow to the right, a slanted arrow from the top left corner down "
       "to the bottom right corner, and a dashed arrow down the right side. First: S to F(S) by iota, S to G by f, "
       "F(S) to G dashed. Second: R to R mod I by pi, R to S by phi, R mod I to S dashed. Third: V times W to V tensor "
       "W, V times W to U by beta, V tensor W to U dashed. Fourth: X to Y by q, X to Z by g, Y to Z dashed.")

PANELS = [
    (("S", "F(S)", "G"), (r"\iota", "f", r"\varphi"), "free group (A3)"),
    (("R", "R/I", "S"), (r"\pi", r"\varphi", r"\bar\varphi"), "quotient ring (A4)"),
    ((r"V \times W", r"V \otimes W", "U"), (r"\otimes", r"\beta", r"\tilde\beta"), "tensor product (A2)"),
    (("X", "Y", "Z"), ("q", "g", r"\bar g"), "quotient space (G1)"),
]


@figure("f6-yon-universal", size=(FULL, 1.5), panels=4, alt=ALT)
def universal(*cs):
    for c, (objs, arrs, cap) in zip(cs, PANELS):
        d = Diagram(c)
        d.obj("A", (0.0, 1.0), objs[0])
        d.obj("B", (2.0, 1.0), objs[1])
        d.obj("C", (2.0, 0.0), objs[2])
        for k, tex in zip("ABC", objs):                 # the canvas cannot measure \times and \otimes
            if "times" in tex:
                d.half[k] = (0.42, d.half[k][1])
        d.arr("A", "B", arrs[0])
        d.arr("A", "C", arrs[1], side="right")
        d.arr("B", "C", arrs[2], dash="dashed", color="accent")
        c.caption = cap
