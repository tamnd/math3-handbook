"""F6, Chapter 4, fig:yon-sierpinski. Open sets of a space as continuous maps to the Sierpiński space.

Left: X = {a, b, c} with the open sets ∅, {a}, {a, b} and X, drawn as nested boxes. Right: the Sierpiński space
S = {0, 1} with the open sets ∅, {1} and S. The open set U = {a, b} is the map χ_U with χ_U(a) = χ_U(b) = 1 and
χ_U(c) = 0, drawn in the accent colour. The program lists the topologies on a set with three elements, checks that
there are 29, and for each one checks that χ ↦ χ^{-1}(1) is a bijection from the continuous maps X → S to the open
sets.
"""

from itertools import combinations, product

from mhb.figlib import FULL, figure

from _f6 import Diagram

PTS = ("a", "b", "c")
SUB = [frozenset(c) for k in range(4) for c in combinations(PTS, k)]
FULLSET, EMPTY = frozenset(PTS), frozenset()


def is_topology(T):
    return (EMPTY in T and FULLSET in T and all(u | v in T and u & v in T for u in T for v in T))


middle = [s for s in SUB if s not in (EMPTY, FULLSET)]
tops = []
for k in range(len(middle) + 1):
    for c in combinations(middle, k):
        T = frozenset(c) | {EMPTY, FULLSET}
        if is_topology(T):
            tops.append(T)
assert len(tops) == 29
S_OPEN = [frozenset(), frozenset({1}), frozenset({0, 1})]
for T in tops:
    cont = []
    for v in product((0, 1), repeat=3):
        chi = dict(zip(PTS, v))
        if all(frozenset(x for x in PTS if chi[x] in V) in T for V in S_OPEN):
            cont.append(chi)
    images = {frozenset(x for x in PTS if chi[x] == 1) for chi in cont}
    assert len(images) == len(cont) and images == set(T)
X_T = frozenset({EMPTY, frozenset("a"), frozenset("ab"), FULLSET})
assert X_T in tops

ALT = ("Left: three dots a, b, c with nested rounded boxes around a, around a and b, and around all three. Right: two "
       "dots 0 and 1 with a box around 1. Accent arrows go from a and b to 1, and from c to 0.")


@figure("f6-yon-sierpinski", size=(FULL, 1.8), alt=ALT)
def sierpinski(c):
    d = Diagram(c)
    at = {"a": (0.0, 0.0), "b": (0.8, 0.0), "c": (1.6, 0.0)}
    for k, p in at.items():
        d.obj(k, p, k, dot=True)
    c.rounded_rect(-0.25, -0.38, 0.25, 0.25, 0.1, color="ink")          # {a}
    c.rounded_rect(-0.37, -0.48, 1.07, 0.37, 0.12, color="ink")         # {a, b}
    c.rounded_rect(-0.49, -0.58, 1.89, 0.49, 0.14, color="ink")         # X
    c.label((0.8, 0.6), r"$X$", pos="above", size="small")
    d.obj("0", (4.0, -0.5), "0", dot=True)
    d.obj("1", (4.0, 0.5), "1", dot=True)
    c.rounded_rect(3.7, 0.2, 4.3, 0.85, 0.12, color="ink")
    c.label((4.0, 1.0), r"$S$", pos="above", size="small")
    d.arr("a", "1", "", color="accent", bend=0.12)
    d.arr("b", "1", "", color="accent", bend=0.08)
    d.arr("c", "0", "", color="accent", bend=-0.08)
    c.label((3.0, 0.6), r"$\chi_U$", pos="above", color="accent", size="small")
