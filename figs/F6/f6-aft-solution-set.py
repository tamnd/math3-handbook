"""F6, Chapter 7, fig:aft-solution-set. The solution set condition as a factorization through a set of objects.

Left: the condition for a functor G at an object X. Each morphism f: X → G(Y) factors as f = G(h) ∘ f_i through one
of the morphisms f_i: X → G(A_i) of the solution set, by a morphism h: A_i → Y, dashed. Right: the maps from the set
{x} with one element to the symmetric group S_3, one for each element of S_3, and the subgroup that the image of each
map generates. Each map factors through the inclusion of its subgroup, so the five subgroups form a solution set for
the maps from {x} to S_3. The program computes the subgroup that each element generates. It checks that there are 5
of them, of the orders 1, 2, 2, 2 and 3, and that the map x ↦ σ takes its values in the subgroup that σ generates.
"""

from itertools import permutations

from mhb.figlib import FULL, figure

from _f6 import Diagram, Perm

S3 = [Perm(p) for p in permutations((1, 2, 3))]
e = Perm.identity(3)


def generated(gens):
    H = {e}
    while True:
        new = {g * h for g in gens for h in H} | H
        if new == H:
            return frozenset(H)
        H = new


subgroups = {s: generated([s]) for s in S3}
distinct = set(subgroups.values())
assert len(distinct) == 5
assert sorted(len(H) for H in distinct) == [1, 2, 2, 2, 3]
assert all(s in subgroups[s] for s in S3)
assert all(g * h in H for H in distinct for g in H for h in H)


def cycle(p):
    """The permutation p of {1, 2, 3} in cycle notation."""
    if p == e:
        return "e"
    if p * p == e:
        a = [i for i in (1, 2, 3) if p[i - 1] != i]
        return rf"({a[0]}\,{a[1]})"
    return r"(1\,2\,3)" if p[0] == 2 else r"(1\,3\,2)"


def name(H):
    if len(H) == 1:
        return r"\{e\}"
    if len(H) == 3:
        return "A_3"
    (t,) = [h for h in H if h != e]
    return rf"\langle {cycle(t)} \rangle"


ALT = ("Left: X with an arrow f_i to G(A_i) and an arrow f to G(Y), and a dashed arrow G(h) from G(A_i) to G(Y). Right: "
       "the six elements of S_3 in a column on the left, the five subgroups in a column on the right, and an arrow from "
       "each element to the subgroup that it generates.")


@figure("f6-aft-solution-set", size=(FULL, 2.2), panels=2, alt=ALT)
def solution_set(a, b):
    d = Diagram(a)
    d.obj("X", (0.0, 1.2))
    d.obj("A", (2.2, 1.2), r"G(A_i)")
    d.obj("Y", (2.2, 0.0), r"G(Y)")
    d.arr("X", "A", r"f_i")
    d.arr("X", "Y", "f", side="right")
    d.arr("A", "Y", r"G(h)", dash="dashed", color="accent")
    a.caption = "the condition at $X$"
    order = sorted(S3, key=lambda s: (len(subgroups[s]), cycle(s)))
    groups = sorted(distinct, key=lambda H: (len(H), name(H)))
    g = Diagram(b)
    for i, s in enumerate(order):
        g.obj("s" + cycle(s), (0.0, 2.0 - 0.4 * i), cycle(s))
    for j, H in enumerate(groups):
        rows = [2.0 - 0.4 * i for i, s in enumerate(order) if subgroups[s] == H]
        g.obj("H" + name(H), (2.2, sum(rows) / len(rows)), name(H), color="accent")
    for s in order:
        g.arr("s" + cycle(s), "H" + name(subgroups[s]), "", color="muted")
    b.caption = r"$x \mapsto \sigma$ and $\langle \sigma \rangle$"
