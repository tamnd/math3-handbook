"""F10, Chapter 8, fig:lawt-open-closed. The open and the closed operator of u = {0} on the chain 0 < 1 < 2.

Each panel draws the four sieves on 2 as dots in a row, and an arrow from each sieve to its image; a sieve that does
not move has no arrow. The program computes u => - and u v - at each stage of the chain, checks the table of
@ex:lawt-chain at the stage 2, checks that both are among the eight operators found by the search of Section 8.3, that
they are the operators of the topologies J_{0} and J_{1,2} (so that the subtoposes are the presheaves on {0} and on
{1, 2}), and that their meet is the identity operator.
"""

import numpy as np

from mhb.figlib import FULL, figure

from _lawt import implies_op, meet, op_of_set, or_op, poset_operators, same, sieves

P = (0, 1, 2)


def leq(a, b):
    return a <= b


U = frozenset({0})
IMP = implies_op(P, leq, U)
OR = or_op(P, leq, U)
OPS = poset_operators(P, leq)
assert len(OPS) == 8
assert any(same(P, IMP, j) for j in OPS) and any(same(P, OR, j) for j in OPS)
assert same(P, IMP, op_of_set(P, leq, U)) and same(P, OR, op_of_set(P, leq, frozenset(P) - U))
IDENT = {p: {S: S for S in IMP[p]} for p in P}
assert same(P, meet(P, IMP, OR), IDENT)

S2 = sieves(P, leq)[2]
assert len(S2) == 4
F = frozenset
assert [IMP[2][S] for S in S2] == [F(), F({0, 1, 2}), F({0, 1, 2}), F({0, 1, 2})]
assert [OR[2][S] for S in S2] == [F({0}), F({0}), F({0, 1}), F({0, 1, 2})]


def tex(S):
    return "\\varnothing" if not S else "\\{" + ",".join(map(str, sorted(S))) + "\\}"


ALT = ("Two panels, each with four dots in a row for the sieves empty, 0, 0 1 and 0 1 2 on the element 2. In the "
       "panel of u implies minus, arrows go from the sieves 0 and 0 1 to 0 1 2. In the panel of u or minus, one arrow "
       "goes from the empty sieve to 0.")


def panel(c, op, name):
    c.view(-0.45, 3.45, -0.4, 1.0)
    for i, S in enumerate(S2):
        c.point((i, 0.0), r=2.0)
        c.label((i, 0.0), tex(S), pos="below", size="scriptsize", gap=3.0)
    for i, S in enumerate(S2):
        k = S2.index(op[2][S])
        if k == i:
            continue
        h = 0.2 + 0.14 * abs(k - i)
        ts = np.linspace(0.0, 1.0, 30)
        pts = [((1 - t) ** 2 * i + 2 * t * (1 - t) * (i + k) / 2 + t ** 2 * k, 2 * t * (1 - t) * h + 0.08)
               for t in ts]
        c.path(pts, color="accent", arrow="->", smooth=True)
    c.caption = name


@figure("f10-lawt-open-closed", size=(FULL * 0.9, 1.1), panels=2, alt=ALT)
def open_closed(a, b):
    panel(a, IMP, "$u \\Rightarrow {-}$, open: $\\mathsf{PSh}(\\{0\\})$")
    panel(b, OR, "$u \\vee {-}$, closed: $\\mathsf{PSh}(\\{1, 2\\})$")
