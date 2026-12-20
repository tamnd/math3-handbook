"""F6, Chapter 8, fig:mnd-laws. The unit laws and the associative law of a monad, traced for the list monad on X = {a, b}.

Left: the unit laws μ ∘ η_T = 1 = μ ∘ T(η), on the list [a, b]. The unit η_T wraps the whole list, T(η) wraps each
letter, and μ flattens both back to [a, b]. Right: the associative law μ ∘ T(μ) = μ ∘ μ_T, on a list of lists of
lists. The map T(μ) flattens each member, μ_T flattens the outer level, and both paths give [a, b, a, b]. The program
checks the unit laws on the 15 lists of length at most 3, and the associative law on the 3307 lists of lists of lists
with at most 2 members at each level.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f6 import Diagram


def lists(items, k):
    return [list(t) for n in range(k + 1) for t in product(items, repeat=n)]


def flat(L):
    return [x for w in L for x in w]


X = ["a", "b"]
T1 = lists(X, 3)
assert len(T1) == 15
for w in T1:
    assert flat([w]) == w                          # μ ∘ η_T = 1
    assert flat([[x] for x in w]) == w             # μ ∘ T(η) = 1
L1 = lists(X, 2)
L2 = lists([tuple(w) for w in L1], 2)
L3 = lists([tuple(tuple(v) for v in w) for w in L2], 2)
assert (len(L1), len(L2), len(L3)) == (7, 57, 3307)
for L in L3:
    assert flat([flat(M) for M in L]) == flat(flat(L))   # μ ∘ T(μ) = μ ∘ μ_T

W = [[["a"], ["b"]], [["a", "b"]]]
assert [flat(M) for M in W] == [["a", "b"], ["a", "b"]]
assert flat(W) == [["a"], ["b"], ["a", "b"]]
assert flat([flat(M) for M in W]) == flat(flat(W)) == ["a", "b", "a", "b"]

ALT = ("Left: [a, b] at the left and at the right, with [[a, b]] above and [[a], [b]] below; eta_T and T(eta) go out "
       "of the left copy and mu comes into the right copy. Right: a square from [[[a], [b]], [[a, b]]] to [a, b, a, b], "
       "through [[a, b], [a, b]] along T(mu) and through [[a], [b], [a, b]] along mu_T.")


@figure("f6-mnd-laws", size=(FULL, 1.9), panels=2, ratios=(1.0, 1.45), alt=ALT)
def laws(a, b):
    d = Diagram(a, size="footnotesize", label_size="scriptsize")
    d.obj("w", (0.0, 0.8), r"[a,b]")
    d.obj("top", (1.2, 1.6), r"[[a,b]]")
    d.obj("bot", (1.2, 0.0), r"[[a],[b]]")
    d.obj("v", (2.4, 0.8), r"[a,b]", color="accent")
    d.arr("w", "top", r"\eta_T")
    d.arr("w", "bot", r"T(\eta)", side="right")
    d.arr("top", "v", r"\mu")
    d.arr("bot", "v", r"\mu", side="right")
    a.caption = "the unit laws on $[a,b]$"
    e = Diagram(b, size="footnotesize", label_size="scriptsize")
    e.obj("W", (0.0, 1.6), r"[[[a],[b]],[[a,b]]]")
    e.obj("R", (3.6, 1.6), r"[[a,b],[a,b]]")
    e.obj("D", (0.0, 0.0), r"[[a],[b],[a,b]]")
    e.obj("Z", (3.6, 0.0), r"[a,b,a,b]", color="accent")
    e.arr("W", "R", r"T(\mu)")
    e.arr("W", "D", r"\mu_T", side="right")
    e.arr("R", "Z", r"\mu")
    e.arr("D", "Z", r"\mu", side="right")
    b.caption = "the associative law"
