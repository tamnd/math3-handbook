"""F6, Chapter 5, fig:lim-product. The product of two sets and its universal property.

Left: the product diagram. Two maps f: T → X and g: T → Y factor through the projections p_1, p_2 of X × Y by
exactly one map ⟨f, g⟩, dashed. Right: X = {a, b} and Y = {1, 2, 3}, and X × Y as a grid of six dots, with p_1 and
p_2 read off the columns and the rows. The program checks the universal property in FinSet for these two sets: for
every set T with at most three elements and every pair f: T → X, g: T → Y there is exactly one u: T → X × Y with
p_1 ∘ u = f and p_2 ∘ u = g. It also checks that a set of six elements with other maps to X and Y fails the test.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram

X = ("a", "b")
Y = (1, 2, 3)
P = list(product(X, Y))


def maps(A, B):
    return [dict(zip(A, v)) for v in product(B, repeat=len(A))]


def factorizations(apex, p1, p2):
    """For each T and each pair (f, g), the number of maps u: T → apex with p1 ∘ u = f and p2 ∘ u = g."""
    counts = []
    for n in range(4):
        T = tuple(range(n))
        for f in maps(T, X):
            for g in maps(T, Y):
                counts.append(sum(all(p1[u[t]] == f[t] and p2[u[t]] == g[t] for t in T) for u in maps(T, apex)))
    return counts


counts = factorizations(P, {p: p[0] for p in P}, {p: p[1] for p in P})
assert len(counts) == 1 + 6 + 36 + 216 and set(counts) == {1}
# Six elements with the projections of the grid, but (b, 3) replaced by a second copy of (b, 2): not a product.
bad = list(range(6))
q1 = dict(zip(bad, "aaabbb"))
q2 = dict(zip(bad, (1, 2, 3, 1, 2, 2)))
bad_counts = factorizations(bad, q1, q2)
assert 0 in bad_counts and max(bad_counts) > 1     # some pairs do not factor, some factor twice

ALT = ("Left: T at the top with a dashed arrow down to X times Y, and arrows f and g to X on the left and Y on the "
       "right; X times Y has arrows p 1 to X and p 2 to Y. Right: a grid of six dots with two columns a, b and three "
       "rows 1, 2, 3.")


@figure("f6-lim-product", size=(FULL, 1.9), panels=2, alt=ALT)
def product_fig(a, b):
    d = Diagram(a)
    d.obj("T", (0.0, 1.2))
    d.obj("P", (0.0, 0.0), r"X \times Y")
    d.half["P"] = (0.45, d.half["P"][1])
    d.obj("X", (-1.5, 0.0))
    d.obj("Y", (1.5, 0.0))
    d.arr("T", "X", "f", side="right")
    d.arr("T", "Y", "g")
    d.arr("P", "X", "p_1")
    d.arr("P", "Y", "p_2", side="right")
    d.arr("T", "P", r"\langle f, g \rangle", side="left", dash="dashed", color="accent")
    a.caption = "the universal property"
    for i, x in enumerate(X):
        b.label((0.6 * i, -0.45), x, pos="center", size="small")
    for j, y in enumerate(Y):
        b.label((-0.45, 0.5 * j), str(y), pos="center", size="small")
    for i, x in enumerate(X):
        for j, y in enumerate(Y):
            b.point((0.6 * i, 0.5 * j), color="accent", r=2.2)
            b.label((0.6 * i, 0.5 * j), rf"({x}, {y})", pos="right", size="scriptsize")
    b.segment((-0.25, -0.25), (1.25, -0.25), color="muted")
    b.segment((-0.25, -0.25), (-0.25, 1.2), color="muted")
    b.label((0.3, -0.8), "X", pos="center", size="small")
    b.label((-0.85, 0.5), "Y", pos="center", size="small")
    b.caption = r"$X \times Y$ for $|X| = 2$, $|Y| = 3$"
