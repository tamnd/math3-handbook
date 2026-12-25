"""F14, Chapter 1, fig:mnct-lax. The equations of a lax monoidal functor.

(a) The hexagon for three factors. (b) The square for the left unit. The program checks both equations for the power
set functor from sets to sets with φ(S, T) = S × T, on all subsets of small sets.
"""

from itertools import chain, combinations, product

from mhb.figlib import FULL, figure

from _f14 import Diagram


def subsets(X):
    X = sorted(X)
    return [frozenset(c) for c in chain.from_iterable(combinations(X, k) for k in range(len(X) + 1))]


phi = lambda S, T: frozenset(product(S, T))
direct = lambda f, S: frozenset(f(x) for x in S)          # the map P(f)
alpha = lambda t: (t[0][0], (t[0][1], t[1]))
A, B, C = range(2), range(2), range(1)
for S, T, U in product(subsets(A), subsets(B), subsets(C)):
    assert direct(alpha, phi(phi(S, T), U)) == phi(S, phi(T, U))
    assert direct(lambda t: t[1], phi(frozenset({"*"}), S)) == S

ALT = ("Left: a diagram with three rows and two columns. The left column goes from (FA FB)FC by phi times 1 to F(AB)FC "
       "and by phi to F((AB)C). The right column goes from FA(FB FC) by 1 times phi to FA F(BC) and by phi to F(A(BC)). "
       "The top arrow is alpha and the bottom arrow is F alpha. Right: a square from I FA by phi zero times 1 to FI FA, "
       "by phi to F(IA), and by F lambda to FA, with the other route lambda from I FA to FA.")


@figure("f14-mnct-lax", size=(FULL, 2.5), panels=2, ratios=(1.25, 1.0), alt=ALT)
def lax(a, b):
    d = Diagram(a, size="small", label_size="footnotesize")
    d.obj("1", (0.0, 2.8), r"(FA \, FB) \, FC")
    d.obj("2", (3.4, 2.8), r"FA \, (FB \, FC)")
    d.obj("3", (0.0, 1.4), r"F(AB) \, FC")
    d.obj("4", (3.4, 1.4), r"FA \, F(BC)")
    d.obj("5", (0.0, 0.0), r"F((AB)C)")
    d.obj("6", (3.4, 0.0), r"F(A(BC))")
    d.arr("1", "2", r"\alpha")
    d.arr("1", "3", r"\varphi \otimes 1", side="right", color="accent")
    d.arr("3", "5", r"\varphi", side="right", color="accent")
    d.arr("2", "4", r"1 \otimes \varphi", color="accent")
    d.arr("4", "6", r"\varphi", color="accent")
    d.arr("5", "6", r"F(\alpha)")
    a.caption = "three factors"
    e = Diagram(b, size="small", label_size="footnotesize")
    e.obj("1", (0.0, 2.8), r"I \, FA")
    e.obj("2", (2.6, 2.8), "FA")
    e.obj("3", (0.0, 0.7), r"FI \, FA")
    e.obj("4", (2.6, 0.7), "F(IA)")
    e.arr("1", "2", r"\lambda_{FA}")
    e.arr("1", "3", r"\varphi_0 \otimes 1", side="right", color="accent")
    e.arr("3", "4", r"\varphi", color="accent")
    e.arr("4", "2", r"F(\lambda_A)", side="right")
    b.caption = "the unit on the left"
