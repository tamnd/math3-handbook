"""F7, Chapter 6, fig:girsn-adequacy. The induction of adequacy on a derivation of λx.x : Nat → Nat.

Each row is a judgement of the derivation, from the axiom at the top to the conclusion, with its rule and the fact
that thm:girsn-adequacy proves for it. The last rule, ∀E, is marked: the intersection over all candidates R is used
at R = [[Nat]]ρ, and prop:girsn-substitution turns [[X → X]]ρ[X ↦ [[Nat]]ρ] into [[Nat → Nat]]ρ. The program forms
the instance of the ∀E row by substitution in the body X → X and checks it against the conclusion.
"""

from mhb.figlib import FULL, figure

BODY = "X → X"
INSTANCE = BODY.replace("X", "Nat")
assert INSTANCE == "Nat → Nat"


def t(s):
    return s.replace("→", r"\to ").replace("∀", r"\forall ").replace("Nat", r"\mathrm{Nat}")


ROWS = [
    ("x : X ⊢ x : X", r"\mathrm{var}", r"N \in R \Rightarrow x[x := N] \in R", False),
    ("⊢ λx.x : " + BODY, r"{\to}\mathrm{I}", r"\lambda x.x \in R \to R", False),
    ("⊢ λx.x : ∀X." + BODY, r"{\forall}\mathrm{I}", r"\lambda x.x \in \textstyle\bigcap_{R} R \to R", False),
    ("⊢ λx.x : " + INSTANCE, r"{\forall}\mathrm{E}", r"R = \lBrack \mathrm{Nat}\rBrack \rho:\ \lambda x.x \in \lBrack \mathrm{Nat} \to \mathrm{Nat}\rBrack \rho", True),
]
assert ROWS[-1][0].endswith(INSTANCE) and ROWS[2][0].endswith("∀X." + BODY)
H = 1.75
ALT = ("Four rows, one for each judgement of a derivation, joined by downward arrows. Row 1: x : X proves x : X, by "
       "the rule var; for N in R, x with N put for x is in R. Row 2: lambda x dot x : X to X, by arrow introduction; "
       "lambda x dot x is in R to R. Row 3: lambda x dot x : for all X, X to X, by forall introduction; it is in the "
       "intersection over all R of R to R. Row 4, marked: lambda x dot x : Nat to Nat, by forall elimination; with R "
       "the set of Nat, it is in the set of Nat to Nat.")


@figure("f7-girsn-adequacy", size=(FULL, H), alt=ALT)
def adequacy(c):
    c.view(0, FULL, 0, H)
    ys = [H - 0.2 - k * 0.43 for k in range(len(ROWS))]
    for k, ((judgement, rule, fact, marked), y) in enumerate(zip(ROWS, ys)):
        col = "series1" if marked else "ink"
        if marked:
            c.rounded_rect(0.02, y - 0.16, FULL - 0.02, y + 0.16, 0.05, color="series1", width=0.5)
        jt = judgement.replace("λ", r"\lambda ").replace("⊢", r"\vdash ")
        c.label((0.12, y), t(jt), pos="right", size="scriptsize", color=col, gap=0)
        c.label((2.0, y), rule, pos="center", size="scriptsize", color="muted")
        c.label((2.35, y), fact, pos="right", size="scriptsize", color=col, gap=0)
        if k:
            c.arrow((0.6, ys[k - 1] - 0.12), (0.6, y + (0.17 if marked else 0.12)), width=0.5, color="muted")
