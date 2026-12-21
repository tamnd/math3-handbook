"""F6, Chapter 11, fig:kan-left. The left Kan extension of F along K, and an instance with C = 1 and D = 2.

(a) The functor F : C → E extends along K : C → D to Lan_K F : D → E, with the transformation η : F ⇒ (Lan_K F) K, and
each α : F ⇒ S K is (β K) η for exactly one β. (b) For K : 1 → 2 that picks the object 0, and F with the value A = {a_1,
a_2, a_3}, the left Kan extension is the identity map of A on the morphism 0 → 1. The program checks the universal
property against all 60 functors S : 2 → Set with sets of at most 3 elements. In each case both sides have |S(0)|^3
transformations.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram

A = (0, 1, 2)


def maps(m, n):
    """All maps from {0, ..., m - 1} to {0, ..., n - 1}, as tuples."""
    return list(product(range(n), repeat=m))


def nats(F, G):
    """The transformations between two functors 2 → Set, each given as (|F(0)|, |F(1)|, F(0 → 1))."""
    return [(b0, b1) for b0 in maps(F[0], G[0]) for b1 in maps(F[1], G[1])
            if all(G[2][b0[i]] == b1[F[2][i]] for i in range(F[0]))]


L = (3, 3, A)                                                  # Lan_K F: the identity A → A
eta = A                                                        # η : F ⇒ (Lan_K F)(0) = A, the identity
S_all = [(m, n, f) for m in range(4) for n in range(4) for f in maps(m, n)]
assert len(S_all) == 60
for S in S_all:
    alphas = maps(3, S[0])                                     # α : F ⇒ S K is a map A → S(0)
    betas = nats(L, S)
    image = [tuple(b0[eta[i]] for i in A) for b0, b1 in betas] # α = (β K) η
    assert sorted(image) == sorted(alphas) and len(set(image)) == len(image) == S[0] ** 3

ALT = ("Left: a triangle of categories. C at the top left, D below it with the arrow K, and E at the right with the "
       "arrow F from C. A dashed arrow Lan K F goes from D to E, and a double arrow eta sits inside the triangle. "
       "Right: two columns of three dots, over the objects 0 and 1 of the category 2. Arrows join each dot of the "
       "first column to the dot at the same height in the second.")


def triangle(c, ext, cell):
    d = Diagram(c)
    d.obj("C", (0.0, 1.3), r"\mathcal{C}")
    d.obj("D", (0.0, 0.0), r"\mathcal{D}")
    d.obj("E", (2.2, 0.65), r"\mathcal{E}")
    d.arr("C", "D", "K", side="right")
    d.arr("C", "E", "F")
    d.arr("D", "E", ext, side="right", dash="dashed", offset=0.06)
    c.label((0.65, 0.65), cell, color="accent", size="footnotesize", pos="center")


def columns(c, values, top):
    d = Diagram(c, size="scriptsize")
    for x, col in enumerate(values):
        for i, v in enumerate(col):
            d.obj(f"{x}{i}", (1.4 * x, 1.1 - 0.5 * i), v, dot=True)
        c.label((1.4 * x, -0.45), top[x], pos="center", size="scriptsize", color="muted")
    return d


@figure("f6-kan-left", size=(FULL, 2.0), panels=2, alt=ALT)
def left_fig(a, b):
    triangle(a, r"\operatorname{Lan}_K F", r"\Downarrow \eta")
    a.caption = r"the left Kan extension"
    names = [f"a_{i + 1}" for i in A]
    d = columns(b, [names, names], [r"0", r"1"])
    for i in A:
        d.arr(f"0{i}", f"1{i}", color="accent")
    b.caption = r"$\operatorname{Lan}_K F$ for $K \colon \mathsf{1} \to \mathsf{2}$"
