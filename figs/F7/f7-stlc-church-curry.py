"""F7, Chapter 2, fig:stlc-church-curry. One term in the style of Church and its erasure in the style of Curry.

Left, λx:o.λy:o→o.x, which f7stlc.check gives the one type o → (o → o) → o. Right, its erasure λx.λy.x, whose
principal type α → β → α comes from f7stlc.equations and f7stlc.unify (no equations: the term has no application),
and three of its instances, each checked by putting the types for α and β. The first instance is the type on the
left.
"""

from f7stlc import _apply, check, equations, parse_type, parse_typed, rename, show_typed, stex, ty_show, unify

from mhb.figlib import FULL, figure

CHURCH = parse_typed("λx:o.λy:o→o.x")
TYPE = check((), CHURCH)["type"]
assert ty_show(TYPE) == "o → (o → o) → o"
ERASED = show_typed(CHURCH, types=False)
assert ERASED == "λx.λy.x"
TAU, EQS = equations(ERASED)
SUBST, LOG = unify(EQS)
PRINCIPAL = rename(_apply(SUBST, TAU))
assert EQS == [] and ty_show(PRINCIPAL) == "α → β → α"

INSTANCES = [("o", "o → o"), ("o", "o"), ("o → o", "o")]
ROWS = []
for a, b in INSTANCES:
    inst = _apply({"α": parse_type(a), "β": parse_type(b)}, PRINCIPAL)
    ROWS.append((a, b, ty_show(inst)))
assert [r[2] for r in ROWS] == ["o → (o → o) → o", "o → o → o", "(o → o) → o → o → o"]
assert ROWS[0][2] == ty_show(TYPE)

H = 1.7
ALT = ("Left, a box with the Church-style term lambda x of type o dot lambda y of type o to o dot x, and below it "
       "its one type, o to (o to o) to o. An arrow marked erase goes to the right box, with the Curry-style term "
       "lambda x dot lambda y dot x and its principal type alpha to beta to alpha. Below it, three instances: alpha "
       "o and beta o to o give o to (o to o) to o, the type on the left; alpha o and beta o give o to o to o; alpha "
       "o to o and beta o give (o to o) to o to o to o.")


@figure("f7-stlc-church-curry", size=(FULL, H), alt=ALT)
def church_curry(c):
    c.view(0, FULL, 0, H)
    # left: the Church term
    x0, x1, x2, x3 = 0.02, 1.75, 2.3, FULL - 0.02
    c.rounded_rect(x0, 0.85, x1, H - 0.05, 0.06, color="ink", width=0.6)
    xl = (x0 + x1) / 2
    c.text((xl, H - 0.2), "Church", pos="center", size="footnotesize", color="muted")
    c.label((xl, 1.3), stex(show_typed(CHURCH)), pos="center")
    c.label((xl, 1.08), ":" + stex(ty_show(TYPE)), pos="center", color="series1")
    # the erasure
    c.arrow((x1 + 0.05, 1.3), (x2 - 0.05, 1.3), width=0.6)
    c.text(((x1 + x2) / 2, 1.43), "erase", pos="center", size="footnotesize", color="muted")
    # right: the Curry term, its principal type and three instances
    c.rounded_rect(x2, 0.05, x3, H - 0.05, 0.06, color="ink", width=0.6)
    xm = (x2 + x3) / 2
    c.text((xm, H - 0.2), "Curry", pos="center", size="footnotesize", color="muted")
    c.label((xm, 1.3), stex(ERASED), pos="center")
    c.label((xm, 1.08), ":" + stex(ty_show(PRINCIPAL)), pos="center", color="series2")
    c.segment((x2 + 0.3, 0.92), (x3 - 0.3, 0.92), color="light", width=0.5)
    for i, (a, b, t) in enumerate(ROWS):
        y = 0.75 - 0.24 * i
        c.label((xm - 0.05, y), stex(rf"α := {a},\ β := {b}"), pos="left", size="footnotesize", color="muted", gap=0)
        c.label((xm + 0.05, y), stex(t), pos="right", size="footnotesize", color="series1" if i == 0 else "ink", gap=0)
