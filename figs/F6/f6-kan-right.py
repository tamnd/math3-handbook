"""F6, Chapter 11, fig:kan-right. The right Kan extension of F along K, and the same instance with C = 1 and D = 2.

(a) The functor Ran_K F : D → E comes with the transformation ε : (Ran_K F) K ⇒ F, and each α : S K ⇒ F is ε (β K) for
exactly one β. (b) For K : 1 → 2 that picks the object 0, and F with the value A = {a_1, a_2, a_3}, the right Kan
extension is the map from A to a set with one element. The program checks the universal property against the same 60
functors S, and in each case both sides have 3^|S(0)| transformations.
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


R = (3, 1, (0, 0, 0))                                          # Ran_K F: the map A → 1
eps = A                                                        # ε : (Ran_K F)(0) = A ⇒ F, the identity
S_all = [(m, n, f) for m in range(4) for n in range(4) for f in maps(m, n)]
assert len(S_all) == 60
for S in S_all:
    alphas = maps(S[0], 3)                                     # α : S K ⇒ F is a map S(0) → A
    betas = nats(S, R)
    image = [tuple(eps[b0[i]] for i in range(S[0])) for b0, b1 in betas]   # α = ε (β K)
    assert sorted(image) == sorted(alphas) and len(set(image)) == len(image) == 3 ** S[0]

ALT = ("Left: a triangle of categories. C at the top left, D below it with the arrow K, and E at the right with the "
       "arrow F from C. A dashed arrow Ran K F goes from D to E, and a double arrow epsilon sits inside the triangle. "
       "Right: a column of three dots over the object 0 and one dot over the object 1, with arrows from each of the "
       "three dots to the single dot.")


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


@figure("f6-kan-right", size=(FULL, 2.0), panels=2, alt=ALT)
def right_fig(a, b):
    triangle(a, r"\operatorname{Ran}_K F", r"\Uparrow \varepsilon")
    a.caption = r"the right Kan extension"
    names = [f"a_{i + 1}" for i in A]
    d = columns(b, [names, [r"\ast"]], [r"0", r"1"])
    for i in A:
        d.arr(f"0{i}", "10", color="accent")
    b.caption = r"$\operatorname{Ran}_K F$ for $K \colon \mathsf{1} \to \mathsf{2}$"
