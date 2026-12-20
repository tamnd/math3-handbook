"""F6, Chapter 8, fig:mnd-adjunctions. The Kleisli adjunction, the Eilenberg-Moore adjunction and an adjunction F ⊣ G with the same monad T, joined by the two comparison functors.

The three adjunctions F_T ⊣ G_T, F ⊣ G and F^T ⊣ U^T all have the monad T on C. The comparison functor L goes from the
Kleisli category C_T to D, and the comparison functor K goes from D to the Eilenberg-Moore category C^T. They satisfy
L ∘ F_T = F, G ∘ L = G_T, K ∘ F = F^T and U^T ∘ K = G. The program checks these four equations for the maybe monad, with
D the category of pointed sets, on all objects and morphisms between sets with at most 3 points.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram

# A set is n = {0, ..., n-1}. T(n) = n + 1, with the new point n. A pointed set is (m, p) with p < m.


def comp(g, f):                      # the table of g ∘ f
    return tuple(g[y] for y in f)


def ident(n):
    return tuple(range(n))


def T_map(f, m):                     # T(f): n + 1 → m + 1, keeping the new point
    return tuple(f) + (m,)


def mult(n):                         # μ_n: n + 2 → n + 1, merging the two new points
    return ident(n + 1) + (n,)


def F_obj(n):                        # F(n) = (n + 1, n), the free pointed set
    return (n + 1, n)


def counit(m, p):                    # ε: F(G(m, p)) = (m + 1, m) → (m, p)
    return ident(m) + (p,)


def is_pointed(h, P, Q):
    return len(h) == P[0] and all(0 <= y < Q[0] for y in h) and h[P[1]] == Q[1]


checked = 0
for n in range(4):
    for m in range(4):
        for f in product(range(m), repeat=n):            # a map f: n → m in C
            F_T = comp(ident(m), f)                      # η_m ∘ f, a Kleisli map n → m
            L = comp(counit(*F_obj(m)), T_map(F_T, m + 1))
            assert L == T_map(f, m)                      # L ∘ F_T = F on morphisms
            assert is_pointed(T_map(f, m), F_obj(n), F_obj(m))     # F(f) is a map of pointed sets
            Ff = T_map(f, m)                             # K(F(f)) = F(f), and F^T(f) = T(f) has the same table
            assert comp(Ff, mult(n)) == comp(mult(m), T_map(Ff, m + 1))   # K ∘ F = F^T on morphisms: a map of algebras
            checked += 1
        for k in product(range(m + 1), repeat=n):        # a Kleisli map k: n → T(m)
            L = comp(counit(*F_obj(m)), T_map(k, m + 1))     # L(k) = ε_F(m) ∘ F(k)
            assert is_pointed(L, F_obj(n), F_obj(m))     # L(k) is a map of pointed sets
            G_T = comp(mult(m), T_map(k, m + 1))         # G_T(k) = μ_m ∘ T(k)
            assert L == G_T                              # G ∘ L = G_T, as G forgets the point
            assert G_T == tuple(k) + (m,)                # G_T(k) computed directly: k on n, and the new point to itself
            checked += 1
    assert counit(*F_obj(n)) == mult(n)                  # K(F(n)) = (n + 1, G(ε_F(n))) = (n + 1, μ_n) = F^T(n)
for m in range(1, 4):
    for p in range(m):
        a = counit(m, p)                                 # K(m, p) = (m, G(ε)), and U^T(K(m, p)) = m = G(m, p)
        assert comp(a, ident(m)) == ident(m)             # a ∘ η = 1
        assert comp(a, mult(m)) == comp(a, T_map(a, m))  # a ∘ μ = a ∘ T(a)
        for q in range(1, 4):
            for r in range(q):
                for h in product(range(q), repeat=m):
                    if is_pointed(h, (m, p), (q, r)):    # K(h) = h, so U^T(K(h)) = G(h)
                        assert comp(h, a) == comp(counit(q, r), T_map(h, q))   # h is a map of algebras
                        checked += 1
assert checked > 0


ALT = ("C at the bottom middle. Above it, from left to right, the Kleisli category C_T, the category D and the "
       "Eilenberg-Moore category C^T, each joined to C by a pair of arrows. A dashed arrow L goes from C_T to D and a "
       "dashed arrow K from D to C^T.")


@figure("f6-mnd-adjunctions", size=(FULL, 1.6), alt=ALT)
def adjunctions(c):
    d = Diagram(c, size="small", label_size="footnotesize")
    d.obj("C", (2.0, 0.0), r"\mathcal{C}")
    d.obj("K", (0.0, 1.5), r"\mathcal{C}_T")
    d.obj("D", (2.0, 1.5), r"\mathcal{D}")
    d.obj("E", (4.0, 1.5), r"\mathcal{C}^T")
    d.arr("C", "K", r"F_T", shift=-0.07, side="right")
    d.arr("K", "C", r"G_T", shift=-0.07, side="right")
    d.arr("C", "D", r"F", shift=0.09)
    d.arr("D", "C", r"G", shift=0.09)
    d.arr("C", "E", r"F^T", shift=0.07)
    d.arr("E", "C", r"U^T", shift=0.07)
    d.arr("K", "D", r"L", dash="dashed", color="accent")
    d.arr("D", "E", r"K", dash="dashed", color="accent")
