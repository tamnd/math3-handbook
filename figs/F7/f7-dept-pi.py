"""F7, Chapter 7, fig:dept-pi. The four rules of def:dept-pi as a chart, with the arrow as a special case.

The boxes hold the formation, introduction and elimination rules and the computation rule. The strip below shows what
the rules become when x is not free in B: the type is A → B, the substitution B[x := a] is B, and the rules are →I and
→E of def:stlc-typing. The program checks that the substitution in the conclusion of Π-E leaves B alone exactly when
x is not free in B, on the two codomains of the chapter's examples.
"""

from f7dept import rule

from mhb.figlib import FULL, figure


def free(x, s):
    return x in s.replace("\\", " ").split()


assert free("n", r"\mathrm{Vec}\ n") and not free("x", r"\mathrm{Nat}")
RULES = [
    ("formation", [r"\Gamma \vdash A : \mathrm{Type}", r"\Gamma, x : A \vdash B : \mathrm{Type}"],
     r"\Gamma \vdash \Pi x{:}A.B : \mathrm{Type}", r"\Pi\mathrm{F}"),
    ("introduction", [r"\Gamma, x : A \vdash b : B"], r"\Gamma \vdash \lambda x{:}A.b : \Pi x{:}A.B", r"\Pi\mathrm{I}"),
    ("elimination", [r"\Gamma \vdash f : \Pi x{:}A.B", r"\Gamma \vdash a : A"], r"\Gamma \vdash f\,a : B[x := a]",
     r"\Pi\mathrm{E}"),
    ("computation", [], r"(\lambda x{:}A.b)\,a \to_\beta b[x := a]", ""),
]
H = 2.05
BW = (FULL - 0.1) / 2
ALT = ("Four boxes in two rows and a strip below. Formation: from Gamma proves A : Type and Gamma, x : A proves "
       "B : Type, conclude Gamma proves Pi x : A dot B : Type. Introduction: from Gamma, x : A proves b : B, conclude "
       "Gamma proves lambda x : A dot b : Pi x : A dot B. Elimination: from Gamma proves f : Pi x : A dot B and "
       "Gamma proves a : A, conclude Gamma proves f a : B with a put for x. Computation: lambda x : A dot b applied "
       "to a reduces to b with a put for x. The strip: when x is not free in B, Pi x : A dot B is A to B, B with a "
       "put for x is B, and the rules are arrow introduction and arrow elimination.")


@figure("f7-dept-pi", size=(FULL, H), alt=ALT)
def pi(c):
    c.view(0, FULL, 0, H)
    for k, (name, prem, concl, tag) in enumerate(RULES):
        x0 = 0.02 + (k % 2) * (BW + 0.06)
        y1 = H - 0.03 - (k // 2) * 0.8
        y0 = y1 - 0.74
        c.rounded_rect(x0, y0, x0 + BW, y1, 0.06, color="series1" if k < 3 else "series3", width=0.6)
        c.text((x0 + 0.1, y1 - 0.13), name, pos="right", size="scriptsize", color="muted")
        if prem:
            rule(c, x0 + BW / 2 - 0.1, y0 + 0.3, prem, concl, tag, col="series1")
        else:
            c.label((x0 + BW / 2, y0 + 0.3), concl, pos="center", size="scriptsize")
    y = 0.2
    c.rounded_rect(0.02, y - 0.18, FULL - 0.02, y + 0.18, 0.06, color="muted", width=0.5)
    c.label((0.12, y), r"\text{when } x \text{ is not free in } B:", pos="right", size="scriptsize", color="muted", gap=0)
    c.label((1.75, y), r"\Pi x{:}A.B = A \to B, \quad B[x := a] = B, \quad \Pi\mathrm{I} = {\to}\mathrm{I}, "
            r"\quad \Pi\mathrm{E} = {\to}\mathrm{E}", pos="right", size="scriptsize", gap=0)
