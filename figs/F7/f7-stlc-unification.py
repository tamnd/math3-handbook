"""F7, Chapter 2, fig:stlc-unification. Type inference for S = λx.λy.λz.xz(yz).

Left, the tree of S; each λ carries the type variable of its bound variable and each application the variable of its
result, t1 to t6 in the order of f7stlc.equations (the Go function Equations). Middle, the three equations, one for each
application. Right, the log of f7stlc.unify (the Go function Unify): three steps put, as ExampleReport prints them,
then σ(τ(S)) and the principal type after renaming.
"""

from f7kit import draw_tree, parse_named
from f7stlc import _apply, equations, rename, stex, ty_show, unify

from mhb.figlib import FULL, figure

SRC = "λx.λy.λz.xz(yz)"
M = parse_named(SRC)
TAU, EQS = equations(SRC)
assert ty_show(TAU) == "t1 → t2 → t3 → t6"
EQ_TEXT = [ty_show(a) + " = " + ty_show(b) for a, b in EQS]
assert EQ_TEXT == ["t1 = t3 → t4", "t2 = t3 → t5", "t4 = t5 → t6"]
SUBST, LOG = unify(EQS)
assert LOG == ["put t3 → t4 for t1", "put t3 → t5 for t2", "put t5 → t6 for t4"]
SOLVED = _apply(SUBST, TAU)
assert ty_show(SOLVED) == "(t3 → t5 → t6) → (t3 → t5) → t3 → t6"
assert ty_show(rename(SOLVED)) == "(α → β → γ) → (α → β) → α → γ"

# the variable of each node: a λ has that of its bound variable, an application that of its result
VARS = {"": "t1", "b": "t2", "bb": "t3", "bbb": "t6", "bbbf": "t4", "bbba": "t5"}
APP_OF = ["x z", "y z", "x z(y z)"]   # the applications of the three equations, in order

H = 1.8
DX, DY = 0.34, 0.27
ALT = ("Left, the tree of S: lambda x, lambda y and lambda z, labelled t1, t2 and t3, above an application labelled "
       "t6 of an application x z, labelled t4, to an application y z, labelled t5. Middle, three equations: t1 equals "
       "t3 to t4 from x z, t2 equals t3 to t5 from y z, t4 equals t5 to t6 from the whole body. Right, three steps of "
       "unification: put t3 to t4 for t1, put t3 to t5 for t2, put t5 to t6 for t4. Below, the type that results, "
       "(t3 to t5 to t6) to (t3 to t5) to t3 to t6, and after renaming, (alpha to beta to gamma) to (alpha to beta) "
       "to alpha to gamma.")


@figure("f7-stlc-unification", size=(FULL, H), alt=ALT)
def unification(c):
    c.view(0, FULL, 0, H)
    pos = draw_tree(c, M, (0.12, H - 0.15), DX, DY, bind=False)
    for p, v in VARS.items():
        q = pos[p]
        c.label((q[0] + 0.1, q[1]), stex(v), pos="right", size="footnotesize", color="series1", gap=0)
    xe, xu = 1.75, 3.3
    c.text((xe, H - 0.12), "equations", pos="right", size="footnotesize", color="muted", gap=0)
    c.text((xu, H - 0.12), "unification", pos="right", size="footnotesize", color="muted", gap=0)
    for i, (e, a, step) in enumerate(zip(EQ_TEXT, APP_OF, LOG)):
        y = H - 0.42 - 0.27 * i
        c.label((xe, y), stex(e), pos="right", size="footnotesize", gap=0)
        c.label((xe + 0.95, y), a, pos="right", size="scriptsize", color="muted", gap=0)
        c.text((xu, y), "put", pos="right", size="footnotesize", gap=0)
        what, var = step[4:].split(" for ")
        c.label((xu + 0.28, y), stex(what) + r"\text{ for }" + stex(var), pos="right", size="footnotesize",
                color="series2", gap=0)
    c.segment((xe, 0.62), (FULL - 0.05, 0.62), color="light", width=0.5)
    c.label((xe, 0.42), r"\sigma(\tau(S)) = " + stex(ty_show(SOLVED)), pos="right", size="footnotesize", gap=0)
    c.text((xe, 0.15), "renamed:", pos="right", size="footnotesize", color="muted", gap=0)
    c.label((xe + 0.62, 0.15), stex(ty_show(rename(SOLVED))), pos="right", size="footnotesize", color="series2",
            gap=0)
