"""F6, Chapter 11, fig:kan-adjoints. A right adjoint as a left Kan extension, for the Galois connection F(x) = ⌈x/3⌉.

(a) The chains P = {0, 1, 2, 3, 4, 5, 6} and Q = {0, 1, 2}, with F : P → Q in ink and its right adjoint G(y) = 3 y in
accent. (b) The comma category (F ↓ 1) = {x : F(x) ≤ 1} = {0, 1, 2, 3}. Its largest element is 3, so its colimit in P is
3 = G(1). Among the 84 monotone maps L : Q → P, G is the least one with x ≤ L(F(x)) for all x, which is the universal
property of Lan_F(1_P). Among the 36 monotone maps R : P → Q, F is the greatest one with R(G(y)) ≤ y for all y, so F =
Ran_G(1_Q).
"""

from itertools import combinations_with_replacement

from mhb.figlib import FULL, figure

from _f6 import Diagram

P = range(7)
Q = range(3)


def F(x):
    return -(-x // 3)


def G(y):
    return 3 * y


assert [F(x) for x in P] == [0, 1, 1, 1, 2, 2, 2]
assert all((F(x) <= y) == (x <= G(y)) for x in P for y in Q)          # F ⊣ G
comma = {y: [x for x in P if F(x) <= y] for y in Q}
assert comma[1] == [0, 1, 2, 3] and all(max(comma[y]) == G(y) for y in Q)
up = {y: [x for x in Q if y <= G(x)] for y in P}                       # y ↓ G, for Ran_G(1_Q)
assert all(min(up[x]) == F(x) for x in P)


def monotone(src, tgt):
    """The monotone maps between two chains, as tuples of values."""
    return list(combinations_with_replacement(tgt, len(src)))


Ls = monotone(Q, P)
assert len(Ls) == 84
good = [L for L in Ls if all(x <= L[F(x)] for x in P)]                 # 1_P ⇒ L F
assert tuple(G(y) for y in Q) in good
assert all(all(G(y) <= L[y] for y in Q) for L in good)                 # G is the least: β : G ⇒ L is unique
Rs = monotone(P, Q)
assert len(Rs) == 36
good = [R for R in Rs if all(R[G(y)] <= y for y in Q)]                 # R G ⇒ 1_Q
assert tuple(F(x) for x in P) in good and all(all(R[x] <= F(x) for x in P) for R in good)

ALT = ("Left: a column of seven dots 0 to 6 and, at the right, a column of three dots 0, 1, 2 at the heights of 0, 3 "
       "and 6. Ink arrows go from each x to the ceiling of x over 3, and curved accent arrows go back from y to 3 y. "
       "Right: the column 0 to 6 with the dots 0 to 3 in accent inside a box labelled F over 1, and the dot 3 marked "
       "as the largest, equal to G of 1.")


@figure("f6-kan-adjoints", size=(FULL, 2.4), panels=2, alt=ALT)
def adjoints_fig(a, b):
    d = Diagram(a, size="scriptsize", label_size="scriptsize")
    for x in P:
        d.obj(f"p{x}", (0.0, 0.3 * x), str(x))
    for y in Q:
        d.obj(f"q{y}", (1.6, 0.9 * y), str(y))
    for x in P:
        d.arr(f"p{x}", f"q{F(x)}")
    for y in Q:
        d.arr(f"q{y}", f"p{G(y)}", color="accent", bend=0.25)
    a.label((0.0, -0.4), "P", pos="center", size="small", color="muted")
    a.label((1.6, -0.4), "Q", pos="center", size="small", color="muted")
    a.caption = r"$F \dashv G$"
    for x in P:
        b.point((0.0, 0.3 * x), color="accent" if x in comma[1] else "muted")
        b.label((-0.25, 0.3 * x), str(x), pos="center", size="scriptsize")
    b.rounded_rect(-0.45, -0.15, 0.2, 1.05, 0.08, color="accent")
    b.label((0.35, 0.6), r"(F \downarrow 1)", pos="right", size="scriptsize", color="accent")
    b.label((0.35, 0.9), r"\max = 3 = G(1)", pos="right", size="scriptsize")
    b.caption = r"$(F \downarrow 1)$ and its colimit"
