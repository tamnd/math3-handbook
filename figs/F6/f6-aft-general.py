"""F6, Chapter 7, fig:aft-general. The steps of the proof of the general adjoint functor theorem.

Left: the comma category of X over G. An object is a morphism X → G(A), and a morphism from (A, a) to (B, b) is a
morphism h: A → B with G(h) ∘ a = b. Since G preserves limits, the product P of the solution set A_1, ..., A_k comes
with the morphism p: X → G(P) whose components are the f_i. Right: the four steps, from the solution set to the
product (P, p), from (P, p) to the equalizer (E, x) of all its endomorphisms, and from (E, x) to the universal arrow
(F(X), η_X). The program runs these steps for the inclusion G of the closed sets of a space into all of its subsets,
for each of the 29 topologies on 3 points. For each subset A, the solution set is the set of the closed sets that
contain A. Its product is their intersection, the equalizer step changes nothing in a preorder, and the result is the
closure of A. The program checks that the result is the least closed set that contains A and that it is a left
adjoint of G.
"""

from itertools import chain, combinations, product

from mhb.figlib import FULL, figure

from _f6 import Diagram


def subsets(n):
    return [frozenset(c) for c in chain.from_iterable(combinations(range(n), k) for k in range(n + 1))]


def topologies(n):
    P = subsets(n)
    full, empty = frozenset(range(n)), frozenset()
    rest = [U for U in P if U not in (full, empty)]
    out = []
    for bits in product((0, 1), repeat=len(rest)):
        T = {empty, full} | {U for U, k in zip(rest, bits) if k}
        if all(U | V in T and U & V in T for U in T for V in T):
            out.append(T)
    return out


tops = topologies(3)
assert len(tops) == 29
X = frozenset(range(3))
for T in tops:
    closed = [X - U for U in T]
    for A in subsets(3):
        solution = [C for C in closed if A <= C]          # the comma set: every object of it is reached
        P = X
        for C in solution:                                # the product in a preorder is the meet
            P = P & C
        E = P                                             # the only endomorphism of P is the identity
        assert E in closed and A <= E                     # (E, A ⊆ E) is an object of the comma category
        assert all(E <= C for C in solution)              # and it is initial
        assert all((E <= C) == (A <= C) for C in closed)  # so A ↦ E is left adjoint to the inclusion

ALT = ("Left: X with arrows f_1 and f_k to G(A_1) and G(A_k), and an arrow p to G(P), with arrows G(pi_1) and G(pi_k) "
       "from G(P). Right: four boxes in a column, the solution set, the product, the equalizer and the initial object, "
       "joined by arrows.")


@figure("f6-aft-general", size=(FULL, 2.5), panels=2, alt=ALT)
def general(a, b):
    d = Diagram(a)
    d.obj("X", (0.0, 0.7))
    d.obj("P", (2.1, 0.7), r"G(P)", color="accent")
    d.obj("A1", (4.2, 1.7), r"G(A_1)")
    d.obj("Ak", (4.2, -0.3), r"G(A_k)")
    d.arr("X", "P", "p", color="accent")
    d.arr("X", "A1", r"f_1", bend=0.25)
    d.arr("X", "Ak", r"f_k", side="right", bend=-0.25)
    d.arr("P", "A1", r"G(\pi_1)")
    d.arr("P", "Ak", r"G(\pi_k)", side="right")
    a.label((4.2, 0.75), r"\vdots", pos="center", size="small", color="muted")
    a.caption = "the product in the comma category"
    steps = [r"\{(A_i, f_i)\}", r"(P, p)", r"(E, x)", r"(F(X), \eta_X)"]
    names = ["the solution set", "its product", "the equalizer", "the initial object"]
    for k, (t, n) in enumerate(zip(steps, names)):
        y0 = 2.25 - 0.75 * k
        b.rounded_rect(-0.75, y0 - 0.24, 0.75, y0 + 0.24, 0.1, color="accent" if k == 3 else "muted")
        b.label((0.0, y0), t, pos="center", size="footnotesize")
        b.label((0.95, y0), n, pos="right", size="footnotesize", math=False, color="muted")
        if k < 3:
            b.arrow((0.0, y0 - 0.28), (0.0, y0 - 0.47), color="ink")
    b.caption = "the four steps"
