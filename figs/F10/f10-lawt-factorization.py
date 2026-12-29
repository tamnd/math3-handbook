"""F10, Chapter 8, fig:lawt-factorization. A map of finite spaces and the factorization of its geometric morphism.

The space X has the points a, b, c and the open sets {}, {a}, {a, b} and X. The space Y has two points y1, y2 and all
four subsets open, and h sends y1 to a and y2 to c. So h(Y) = {a, c}, with the subspace open sets {}, {a} and {a, c}.
For the operator of h the closure of an open set U is the largest open set V with h^-1 V = h^-1 U (Section 8.7). The
program checks that h is continuous, computes the closures, checks that they form a closure on the open sets, finds
the closed open sets {}, {a, b} and X, and checks that U -> U n h(Y) is a bijection from them onto the open sets of
h(Y). The top row draws the spaces, the bottom row the toposes of sheaves.
"""

from itertools import combinations

from mhb.figlib import FULL, figure

from _gtop import Diagram

X = ("a", "b", "c")
OX = [frozenset(), frozenset("a"), frozenset("ab"), frozenset(X)]
Y = ("y_1", "y_2")
OY = [frozenset(s) for k in range(3) for s in combinations(Y, k)]
H = {"y_1": "a", "y_2": "c"}


def pre(V):
    return frozenset(y for y in Y if H[y] in V)


assert all(pre(V) in OY for V in OX)                                          # h is continuous


def close(U):
    cands = [V for V in OX if pre(V) == pre(U)]
    best = frozenset().union(*cands)
    assert best in cands                                                      # the largest one exists
    return best


CL = {U: close(U) for U in OX}
for U in OX:
    assert U <= CL[U] and CL[CL[U]] == CL[U]
    for V in OX:
        assert CL[U & V] == CL[U] & CL[V]
CLOSED = [U for U in OX if CL[U] == U]
assert CLOSED == [frozenset(), frozenset("ab"), frozenset(X)]
assert CL[frozenset("a")] == frozenset("ab")
HY = frozenset(H.values())
SUB = {V & HY for V in OX}
assert sorted(map(sorted, SUB)) == [[], ["a"], ["a", "c"]]
assert sorted(map(sorted, (U & HY for U in CLOSED))) == sorted(map(sorted, SUB)) and len(CLOSED) == len(SUB)

ALT = ("Top row: a space Y with two points y 1 and y 2, an arrow to the subspace h of Y with the points a and c, and "
       "an inclusion arrow to the space X with the points a, b, c, whose open sets a and a, b are drawn as nested "
       "boxes. Bottom row: sheaves on Y, an arrow marked surjection to the subtopos of j, and an arrow marked "
       "embedding to sheaves on X.")

YS = {"a": 1.9, "b": 1.45, "c": 1.0}


@figure("f10-lawt-factorization", size=(FULL * 0.9, 2.3), alt=ALT)
def factorization(c):
    c.view(-0.9, 5.4, -0.45, 2.45)
    for i, y in enumerate(Y):
        c.point((0.0, YS[H[y]]), label=y, pos="left", r=2.0)
    for x in sorted(HY):
        c.point((2.2, YS[x]), label=x, pos="left", r=2.0)
    c.rounded_rect(2.0, 1.72, 2.4, 2.08, 0.1, color="muted", width=0.5)
    for x in X:
        c.point((4.4, YS[x]), label=x, pos="left", r=2.0, color="accent" if x == "b" else "ink")
    c.rounded_rect(4.15, 1.72, 4.65, 2.08, 0.1, color="muted", width=0.5)
    c.rounded_rect(4.05, 1.27, 4.75, 2.18, 0.14, color="muted", width=0.5)
    c.arrow((0.35, 1.45), (1.75, 1.45), label="\\text{onto}", pos="above", at=0.5)
    c.arrow((2.6, 1.45), (3.85, 1.45), label="\\subseteq", pos="above", at=0.5)
    c.label((0.0, 0.75), "Y", pos="center", size="footnotesize")
    c.label((2.2, 0.75), "h(Y)", pos="center", size="footnotesize")
    c.label((4.4, 0.75), "X", pos="center", size="footnotesize")
    c.label((4.85, 1.9), "\\overline{\\{a\\}} = \\{a, b\\}", pos="right", size="scriptsize", color="accent")
    d = Diagram(c, size="small", label_size="footnotesize")
    d.obj("Y", (0.0, 0.0), "\\mathsf{Sh}(Y)")
    d.obj("J", (2.2, 0.0), "\\mathsf{Sh}_j(\\mathsf{Sh}(X))", half=(0.62, 0.17))
    d.obj("X", (4.4, 0.0), "\\mathsf{Sh}(X)")
    d.arr("Y", "J", "\\text{surjection}", side="left")
    d.arr("J", "X", "\\text{embedding}", side="left")
