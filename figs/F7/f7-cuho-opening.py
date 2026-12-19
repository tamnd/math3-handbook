"""F7, Chapter 3, fig:cuho-opening. One proof in two forms: a derivation in natural deduction and its proof term.

Left, the derivation of the syllogism (p → q) → (q → r) → p → r with the labels 1, 2, 3, as Extract of
examples/F7/cuho reads it; right, its proof term λx1:p → q.λx2:q → r.λx3:p.x2 (x1 x3), which ExampleInhabit of the
package prints, as a tree. The rule names and the nodes of the tree have the colours of Chapter 2: →I and λ in one
colour, →E and application in a second, assumptions and variables in a third.
"""

from f7cuho import draw_nd, layout, leaf, parse, rule, show, tex
from f7kit import draw_tree, tree_layout
from f7stlc import RULE_COLOR

from mhb.figlib import FULL, figure

GOAL = "(p → q) → (q → r) → p → r"
A = parse(GOAL)
assert show(A) == GOAL
# the three assumptions and the formulas below them, read off the goal
P_Q, Q_R, P = show(A[1]), show(A[2][1]), show(A[2][2][1])
assert (P_Q, Q_R, P) == ("p → q", "q → r", "p")
I, E, V = RULE_COLOR["→I"], RULE_COLOR["→E"], RULE_COLOR["var"]
D = rule(tex(GOAL), r"{\to}\mathrm{I}^{1}", [
    rule(tex(show(A[2])), r"{\to}\mathrm{I}^{2}", [
        rule(tex(show(A[2][2])), r"{\to}\mathrm{I}^{3}", [
            rule("r", r"{\to}\mathrm{E}", [
                leaf(tex(Q_R), 2),
                rule("q", r"{\to}\mathrm{E}", [leaf(tex(P_Q), 1), leaf(P, 3)], color=E)], color=E)], color=I)],
         color=I)], color=I)
M = layout(D)
assert M["depth"] == 6

# the proof term, as a named term for the tree functions of f7kit: ("lam", x, body, A) and ("app", f, a)
TERM = ("lam", "x_1", ("lam", "x_2", ("lam", "x_3",
        ("app", ("var", "x_2"), ("app", ("var", "x_1"), ("var", "x_3"))), P), Q_R), P_Q)
GO = "λx1:p → q.λx2:q → r.λx3:p.x2 (x1 x3)"


def _show(t):
    if t[0] == "var":
        return t[1].replace("_", "")
    if t[0] == "lam":
        return f"λ{t[1].replace('_', '')}:{t[3]}." + _show(t[2])
    a = _show(t[2])
    return _show(t[1]) + " " + (a if t[2][0] == "var" else "(" + a + ")")


assert _show(TERM) == GO

H = 2.15
ROW = 0.31
DX, DY = 0.42, 0.3
ALT = ("Left: a derivation in natural deduction. At the top, the assumptions p to q with the label 1 and p with "
       "the label 3 give q by arrow elimination; the assumption q to r with the label 2 and q give r by arrow "
       "elimination. Three arrow introductions, with the labels 3, 2 and 1, give p to r, then (q to r) to p to r, "
       "then (p to q) to (q to r) to p to r. Right: the proof term as a tree: lambda x1 of type p to q over lambda "
       "x2 of type q to r over lambda x3 of type p over an application of x2 to an application of x1 to x3. The "
       "rules arrow introduction and the lambdas share one colour, the rules arrow elimination and the "
       "applications a second, the assumptions and the variables a third.")


@figure("f7-cuho-opening", size=(FULL, H), alt=ALT)
def opening(c):
    c.view(0, FULL, 0, H)
    draw_nd(c, M, 0.05, 0.12, ROW)
    x0 = 3.55
    rel = tree_layout(TERM, DX, DY)
    assert len(rel) == 8
    kind = {"lam": I, "app": E, "var": V}
    pos = draw_tree(c, TERM, (x0, H - 0.15), DX, DY, bind=False,
                    text=lambda p, t: rf"\lambda {t[1]}" if t[0] == "lam" else ("@" if t[0] == "app" else t[1]),
                    color=lambda p: kind[_at(p)[0]])
    for p, q in pos.items():
        t = _at(p)
        if t[0] == "lam":
            c.label((q[0] + 0.17, q[1]), "{:}" + tex(t[3]), pos="right", size="scriptsize", color="muted", gap=0)


def _at(p):
    t = TERM
    for ch in p:
        t = t[2] if ch in "ab" else t[1]
    return t
