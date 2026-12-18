"""F7, Chapter 2, fig:stlc-rules. The three rules var, →I and →E of the simply typed λ-calculus, one box each.

Each box has the premises above the line, the conclusion below it, the name of the rule at the right end of the line,
and below the box the form of term that picks the rule. The program checks the derivation of fig:stlc-opening with
f7stlc.check: it uses var three times, →E twice and →I twice, one rule for each node of the term.
"""

from f7stlc import RULE_COLOR, RULE_TEX, check, parse_typed, rule_count, text_width

from mhb.figlib import FULL, figure

D = check((), parse_typed("λf:o→o.λx:o.f(fx)"))
assert rule_count(D) == {"var": 3, "→I": 2, "→E": 2}

RULES = [
    ("var", [], r"\Gamma \vdash x : A", r"x : A \text{ in } \Gamma", "a variable"),
    ("→I", [r"\Gamma, x : A \vdash M : B"], r"\Gamma \vdash \lambda x{:}A.M : A \to B",
     r"x \notin \operatorname{dom}(\Gamma)", "an abstraction"),
    ("→E", [r"\Gamma \vdash M : A \to B", r"\Gamma \vdash N : A"], r"\Gamma \vdash M N : B", "", "an application"),
]
WIDTHS = [1.2, 1.75, 2.15]
GAP = 0.1
assert abs(sum(WIDTHS) + 2 * GAP - FULL) < 1e-9
H = 1.25
ALT = ("Three boxes. First, the rule var: with no premises, Gamma proves x of type A, when x of type A is in Gamma; "
       "it is the rule for a variable. Second, the rule arrow introduction: from Gamma, x of type A proves M of "
       "type B, conclude Gamma proves lambda x of type A dot M of type A to B, when x is not in the domain of Gamma; "
       "it is the rule for an abstraction. Third, the rule arrow elimination: from Gamma proves M of type A to B "
       "and Gamma proves N of type A, conclude Gamma proves M N of type B; it is the rule for an application.")


@figure("f7-stlc-rules", size=(FULL, H), alt=ALT)
def rules(c):
    c.view(0, FULL, 0, H)
    x = 0.0
    for (name, prem, concl, side, form), w in zip(RULES, WIDTHS):
        col = RULE_COLOR[name]
        c.rounded_rect(x + 0.02, 0.28, x + w - 0.02, H - 0.03, 0.06, color=col, width=0.6)
        mid, yb = x + w / 2 - 0.12, 0.8   # the rule name takes room at the right
        c.label((mid, yb - 0.16), concl, pos="center", size="small")
        top = text_width(concl, "small")
        if prem:
            pw = [text_width(p, "small") for p in prem]
            span = sum(pw) + 0.3 * (len(prem) - 1)
            px = mid - span / 2
            for p, q in zip(prem, pw):
                c.label((px + q / 2, yb + 0.16), p, pos="center", size="small")
                px += q + 0.3
            top = max(top, span)
        else:
            top = max(top, 0.5)
        c.segment((mid - top / 2, yb), (mid + top / 2, yb), color="ink", width=0.5)
        c.label((mid + top / 2 + 0.02, yb), RULE_TEX[name], pos="right", size="footnotesize", gap=0.5, color=col)
        if side:
            c.label((mid + 0.12, 0.43), side, pos="center", size="footnotesize", color="muted")
        c.text((mid + 0.12, 0.12), form, pos="center", size="footnotesize", color=col)
        x += w + GAP
