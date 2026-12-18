"""F6, Chapter 4, fig:yon-representable. Subsets of X = {1, 2, 3} and maps X → {0, 1}.

Left: the eight subsets of X, ordered by inclusion, as a cube. Right: the eight maps χ: X → {0, 1}, each written as
the word χ(1)χ(2)χ(3), at the place of the subset χ^{-1}(1). The program checks that χ ↦ χ^{-1}(1) is a bijection,
and that it is natural: for all maps f: Y → X between sets with at most three elements and all χ: X → {0, 1},
(χ ∘ f)^{-1}(1) = f^{-1}(χ^{-1}(1)).
"""

from itertools import combinations, product

from mhb.figlib import FULL, figure

from _f6 import Diagram

X = (1, 2, 3)


def subsets(xs):
    return [frozenset(c) for k in range(len(xs) + 1) for c in combinations(xs, k)]


def maps(A, B):
    return [dict(zip(A, v)) for v in product(B, repeat=len(A))]


def pre(chi):
    return frozenset(x for x in chi if chi[x] == 1)


chis = maps(X, (0, 1))
assert sorted(map(sorted, map(pre, chis))) == sorted(map(sorted, subsets(X)))   # a bijection onto P(X)
assert len({pre(c) for c in chis}) == 8
sets = [tuple(range(n)) for n in range(4)]
checked = 0
for A in sets:
    for Y in sets:
        for f in maps(Y, A):
            for chi in maps(A, (0, 1)):
                chif = {y: chi[f[y]] for y in Y}
                assert pre(chif) == frozenset(y for y in Y if f[y] in pre(chi))
                checked += 1
assert checked == 389

ALT = ("Two cubes side by side. Left: the subsets of 1 2 3, from the empty set at the bottom to 1 2 3 at the top. "
       "Right: the words 000, 100, 010, 001, 110, 101, 011, 111 at the same places.")


def name(S):
    return r"\varnothing" if not S else r"\{" + ", ".join(map(str, sorted(S))) + r"\}"


def word(S):
    return "".join("1" if x in S else "0" for x in X)


def cube():
    at = {}
    for S in subsets(X):
        row = [T for T in subsets(X) if len(T) == len(S)]
        i = row.index(S)
        at[S] = (1.2 * (i - (len(row) - 1) / 2), 0.75 * len(S))
    return at


@figure("f6-yon-representable", size=(FULL, 2.1), panels=2, alt=ALT)
def representable(a, b):
    at = cube()
    for c, lab, cap in ((a, name, r"subsets $S \subseteq X$"), (b, word, r"maps $\chi \colon X \to \{0, 1\}$")):
        d = Diagram(c)
        for S, p in at.items():
            d.obj(word(S), p, lab(S))
        for S, T in combinations(subsets(X), 2):
            if S < T and len(T) == len(S) + 1:
                d.arr(word(S), word(T), "", color="muted")
        c.caption = cap
