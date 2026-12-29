"""F10, Chapter 8, fig:lawt-three-forms. The three forms of a Lawvere-Tierney topology.

An operator j gives the closure with chi of the closure of A equal to j chi_A. A closure gives J, the closure of top
in Omega. A subobject J gives back j = chi_J. The program works in the presheaves on the chain 0 < 1 < 2. It finds the
operators by a search (there are 8), lists the subpresheaves of Omega, and for each operator j it computes the closure
of each subpresheaf, checks the three rules of a closure on them, takes J as the closure of top, and checks that
chi_J is j again. It also checks the other round trip: the closure of top for chi_J is J.
"""

from itertools import combinations

from mhb.figlib import FULL, figure

from _gtop import Diagram
from _lawt import poset_operators, restrict, sieves, top

P = (0, 1, 2)


def leq(a, b):
    return a <= b


SV = sieves(P, leq)
OMEGA = [(p, S) for p in P for S in SV[p]]
assert len(OMEGA) == 9


def is_sub(A) -> bool:
    return all((q, restrict(S, q, leq)) in A for (p, S) in A for q in P if leq(q, p))


SUBS = [frozenset(A) for k in range(len(OMEGA) + 1) for A in combinations(OMEGA, k) if is_sub(frozenset(A))]


def chi(A, p, S):
    """The classifying map of A at the element S of Omega(p): the q <= p with S restricted to q in A."""
    return frozenset(q for q in P if leq(q, p) and (q, restrict(S, q, leq)) in A)


def closure(j, A):
    return frozenset((p, S) for (p, S) in OMEGA if j[p][chi(A, p, S)] == top(P, leq, p))


OPS = poset_operators(P, leq)
assert len(OPS) == 8
TOP = frozenset((p, top(P, leq, p)) for p in P)
for j in OPS:
    cl = {A: closure(j, A) for A in SUBS}
    for A in SUBS:
        assert is_sub(cl[A]) and A <= cl[A] and cl[cl[A]] == cl[A]
        for B in SUBS:
            assert cl[A & B] == cl[A] & cl[B]
    J = cl[TOP]
    chi_J = {p: {S: chi(J, p, S) for S in SV[p]} for p in P}
    assert all(chi_J[p] == j[p] for p in P)
    assert closure(chi_J, TOP) == J

ALT = ("Three labels at the corners of a triangle: operators j at the top, universal closures at the lower right, "
       "and dense truth values J at the lower left. An arrow goes from operators to closures with the rule chi of "
       "the closure of A equals j chi A, an arrow from closures to J with the rule J is the closure of top, and an "
       "arrow from J back to operators with the rule j equals chi J.")


@figure("f10-lawt-three-forms", size=(FULL * 0.9, 1.7), alt=ALT)
def three_forms(c):
    c.view(-2.9, 2.9, -0.45, 1.75)
    d = Diagram(c, size="small", label_size="footnotesize")
    d.obj("j", (0.0, 1.45), "\\text{operators } j", half=(0.75, 0.17))
    d.obj("cl", (1.9, 0.0), "\\text{universal closures}", half=(1.0, 0.17))
    d.obj("J", (-1.9, 0.0), "\\text{dense truth values } J", half=(1.15, 0.17))
    d.arr("j", "cl", "\\chi_{\\overline{A}} = j \\, \\chi_A", side="left")
    d.arr("cl", "J", "J = \\overline{\\{\\top\\}}", side="left")
    d.arr("J", "j", "j = \\chi_J", side="left")
    c.text((0.0, 0.55), f"{len(OPS)} operators on the chain", size="scriptsize", color="muted")
