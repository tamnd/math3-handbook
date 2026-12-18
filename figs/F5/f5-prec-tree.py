"""F5, Chapter 3, fig:prec-tree. The derivation of multiplication from the initial functions.

mult = Rec(zero, add(proj^3_3, proj^3_1)) and add = Rec(proj^1_1, succ(proj^3_3)). Each node is a rule (Rec for
primitive recursion, the circle for composition) or an initial function, with the arity of its function beside it.
The program builds the term (f5kit, after examples/F5/prec), checks the arities and the values on small inputs, and
counts the nodes.
"""

from f5kit import P_ADD, P_MULT, box, p_arity, p_eval

from mhb.figlib import FULL, figure


def nodes(t):
    if t[0] in ("zero", "succ", "proj"):
        return 1
    return 1 + sum(nodes(s) for s in t[1:] if isinstance(s, tuple))


assert p_arity(P_ADD) == 2 and p_arity(P_MULT) == 2
assert all(p_eval(P_MULT, x, y) == x * y for x in range(5) for y in range(5))
assert nodes(P_ADD) == 5 and nodes(P_MULT) == 10

ALT = ("A tree with root Rec, arity 2, labelled mult. Its left child is zero, arity 1; its right child is a "
       "composition, arity 3, whose children are add, proj 3 3 and proj 3 1. The node add is Rec, arity 2, with "
       "children proj 1 1 and a composition of succ with proj 3 3.")


@figure("f5-prec-tree", size=(FULL, 3.0), alt=ALT)
def tree(c):
    c.view(-0.2, 6.4, -3.1, 0.35)
    N = {
        "mult": (2.2, 0.0, r"\operatorname{Rec}\ [2]", True), "zero": (0.9, -0.75, r"\operatorname{zero}\ [1]", False),
        "c1": (3.5, -0.75, r"\circ\ [3]", False), "add": (2.0, -1.5, r"\operatorname{Rec}\ [2]", True),
        "p33": (3.5, -1.5, r"\operatorname{proj}^3_3", False), "p31": (4.8, -1.5, r"\operatorname{proj}^3_1", False),
        "p11": (1.0, -2.2, r"\operatorname{proj}^1_1", False), "c2": (3.0, -2.2, r"\circ\ [3]", False),
        "succ": (2.4, -2.85, r"\operatorname{succ}", False), "p33b": (3.7, -2.85, r"\operatorname{proj}^3_3", False),
    }
    for a, b in [("mult", "zero"), ("mult", "c1"), ("c1", "add"), ("c1", "p33"), ("c1", "p31"), ("add", "p11"),
                 ("add", "c2"), ("c2", "succ"), ("c2", "p33b")]:
        c.segment(N[a][:2], N[b][:2], color="muted", width=0.5)
    for k, (x, y, t, acc) in N.items():
        box(c, x - 0.5, y - 0.15, x + 0.5, y + 0.15, t, accent=acc, math=True, size="footnotesize")
    c.label((2.75, 0.0), r"\operatorname{mult}", pos="right", size="footnotesize", color="accent")
    c.label((1.45, -1.5), r"\operatorname{add}", pos="left", size="footnotesize", color="accent")
    c.label((6.3, -0.4), r"\text{[k]: arity}", pos="left", size="scriptsize", color="muted")
