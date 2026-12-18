"""F7, Chapter 2, fig:stlc-opening. The term λf:o→o.λx:o.f(fx) with its typing derivation and its typed tree.

Left, the derivation that f7stlc.check builds, drawn as a proof tree with Γ for the context f : o → o, x : o; it has
two steps →I, two steps →E and three steps var, as ExampleCheck of examples/F7/stlc prints it. Right, the tree of the
term, each node with the type that the derivation gives it, coloured by the rule that concludes it.
"""

from f7kit import draw_tree, tree_layout
from f7stlc import (RULE_COLOR, base, check, draw_proof, parse_type, parse_typed, paths, proof_layout, rule_count,
                    show_typed, stex, ty_show)

from mhb.figlib import FULL, figure

M = parse_typed("λf:o→o.λx:o.f(fx)")
D = check((), M)
assert show_typed(M) == "λf:o → o.λx:o.f(fx)"
assert ty_show(D["type"]) == "(o → o) → o → o"
assert rule_count(D) == {"→I": 2, "→E": 2, "var": 3}
GAMMA = (("f", parse_type("o→o")), ("x", base("o")))
LAYOUT = proof_layout(D, GAMMA)
TYPES = paths(D)
assert [ty_show(TYPES[p]) for p in ["", "b", "bb", "bbf", "bba", "bbaf", "bbaa"]] == [
    "(o → o) → o → o", "o → o", "o", "o → o", "o", "o → o", "o"]
RULE_OF = {"lam": "→I", "app": "→E", "var": "var"}

H = 1.85
ROW = 0.3
DX, DY = 0.45, 0.3
ALT = ("Left: a proof tree. At the top, three judgements by the rule var: Gamma proves f of type o to o, Gamma "
       "proves f of type o to o, Gamma proves x of type o. Arrow elimination gives Gamma proves f x of type o, and "
       "again Gamma proves f(f x) of type o. Arrow introduction gives f of type o to o proves lambda x of type o "
       "dot f(f x) of type o to o, and again the empty context proves lambda f of type o to o dot lambda x of type "
       "o dot f(f x) of type (o to o) to o to o. Gamma is the context f of type o to o, x of type o. Right: the "
       "tree of the term, lambda f over lambda x over an application of f to an application of f to x, with the "
       "type of each node beside it.")


@figure("f7-stlc-opening", size=(FULL, H), alt=ALT)
def opening(c):
    c.view(0, FULL, 0, H)
    y0 = 0.25
    draw_proof(c, LAYOUT, 0.05, y0, ROW)
    c.label((0.05, 0.03), stex("Γ = f : o → o, x : o"), pos="right", size="footnotesize", color="muted", gap=0)
    x0 = 3.6   # the leftmost leaf; the root is 0.75 DX to its right
    rel = tree_layout(M, DX, DY)
    top = H - 0.17
    pos = draw_tree(c, M, (x0, top), DX, DY, bind=False,
                    text=lambda p, t: rf"\lambda {t[1]}" if t[0] == "lam" else ("@" if t[0] == "app" else t[1]),
                    color=lambda p: RULE_COLOR[RULE_OF[_at(p)[0]]])
    for p, q in pos.items():
        tt = ":" + stex(ty_show(TYPES[p]))
        if _at(p)[0] == "var":
            c.label((q[0], q[1] - 0.17), tt, pos="center", size="scriptsize", color="muted")
        else:
            c.label((q[0] + 0.1, q[1]), tt, pos="right", size="scriptsize", color="muted", gap=0)
    assert len(rel) == 7


def _at(p):
    t = M
    for ch in p:
        t = t[2] if ch in "ab" else t[1]
    return t
