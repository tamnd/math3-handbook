"""F7, Chapter 2, fig:stlc-degrees. The term λx.2_o(2_o x) of step 1 of the trace of 2_{o→o} 2_o, with its redexes.

The term is drawn as a tree with each copy of 2_o = λf:o→o.λy:o.f(fy) as one node. f7stlc.typed_redexes finds the
two redexes, at the paths b and ba, both of degree 3, the degree of N = (o → o) → o → o. The strategy of the proof
contracts the one of the largest degree that starts furthest to the right, ba, and f7kit.contract gives the term of
step 2, λx.2_o(λy.x(xy)), as in the trace that ExampleWeakNormalize prints.
"""

from f7kit import contract, parse, show
from f7stlc import check, degree, parse_type, parse_typed, show_typed, stex, ty_show, typed_redexes

from mhb.figlib import FULL, figure

TWO = "(λf:o→o.λy:o.f(fy))"
M = parse_typed(f"λx:o→o.{TWO}({TWO}x)")
REDEXES = typed_redexes(M)
assert REDEXES == [("b", 3), ("ba", 3)]
N = parse_type("N")
assert ty_show(N) == "(o → o) → o → o" and degree(N) == 3
assert ty_show(check((), parse_typed(TWO[1:-1]))["type"]) == ty_show(N)
# the strategy: the largest degree, and among those the redex that starts furthest to the right
NEXT = max(REDEXES, key=lambda r: (r[1], r[0]))[0]
assert NEXT == "ba"
STEP2 = show(contract(parse(show_typed(M, types=False)), NEXT))
assert STEP2 == "λx.(λf.λy.f(fy))(λy.x(xy))"

H = 1.45
DY = 0.32
ALT = ("A tree: lambda x above an application at the path b, whose function is 2 sub o and whose argument is an "
       "application at the path ba of 2 sub o to x. Both applications are redexes of degree 3; the one at ba is "
       "marked as the one the strategy contracts next. At the right: 2 sub o is lambda f of type o to o dot lambda "
       "y of type o dot f(f y), of type N, which is (o to o) to o to o, of degree 3. After the step at ba the term "
       "is lambda x dot 2 sub o applied to lambda y dot x(x y).")


@figure("f7-stlc-degrees", size=(FULL, H), alt=ALT)
def degrees(c):
    c.view(0, FULL, 0, H)
    top = H - 0.15
    P = {"": (0.9, top), "b": (0.9, top - DY), "bf": (0.45, top - 2 * DY), "ba": (1.35, top - 2 * DY),
         "baf": (0.9, top - 3 * DY), "baa": (1.8, top - 3 * DY)}
    TEXT = {"": r"\lambda x", "b": "@", "bf": "2_o", "ba": "@", "baf": "2_o", "baa": "x"}
    COLOR = {"b": "series1", "ba": "series2"}
    for p, q in P.items():
        if p:
            r = P[p[:-1]]
            c.segment((r[0], r[1] - 0.09), (q[0], q[1] + 0.09), color="muted", width=0.5)
    for p, q in P.items():
        c.label(q, TEXT[p], pos="center", color=COLOR.get(p, "ink"), halo=True)
    c.label((P["b"][0] + 0.12, P["b"][1]), r"\texttt{b}:\ \text{degree } 3", pos="right", size="footnotesize",
            color="series1", gap=0)
    c.label((P["ba"][0] + 0.12, P["ba"][1]), r"\texttt{ba}:\ \text{degree } 3,\ \text{contracted next}", pos="right",
            size="footnotesize", color="series2", gap=0)
    x = 3.3
    c.label((x, top - 0.05), r"2_o = " + stex(show_typed(parse_typed(TWO[1:-1])) + " : N"), pos="right",
            size="footnotesize", gap=0)
    c.label((x, top - 0.32), r"N = " + stex(ty_show(N)) + r",\ \text{degree } 3", pos="right", size="footnotesize",
            gap=0)
    c.text((x, top - 0.72), "after the step at ba:", pos="right", size="footnotesize", color="muted", gap=0)
    c.label((x, top - 0.98), stex("λx.2_o(λy.x(xy))"), pos="right", size="footnotesize", gap=0)
    assert STEP2.replace("(λf.λy.f(fy))", "2_o") == "λx.2_o(λy.x(xy))"
