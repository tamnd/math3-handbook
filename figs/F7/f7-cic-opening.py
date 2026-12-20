"""F7, Chapter 9, fig:cic-opening. The rules of the calculus of inductive constructions, one box to a rule, with the
chapter where each rule was first met.

RULES lists the rules of def:cic-judgement (sort, var, const, Π, λ, app, conv), the δ-steps of def:cic-environment
and the inductive declarations with their ι-steps of Chapter 8, each with its origin. The program checks that the
seven typing rules all appear, that each origin has its colour, and that each formula fits in its box.
"""

from f7cic import fits

from mhb.figlib import FULL, figure

RULES = [
    ("sort", r"\mathrm{Sort}\,u : \mathrm{Sort}\,(u+1)", "F4"),
    ("var", r"x : A \in \Gamma \Rightarrow \Gamma \vdash x : A", "Chapter 2"),
    ("const", r"(c : A) \in \mathcal{E} \Rightarrow \mathcal{E}; \Gamma \vdash c : A", "new"),
    ("Π", r"\Pi x{:}A.B : \mathrm{Sort}\,(\mathrm{imax}(u, v))", "Chapter 7"),
    ("λ", r"b : B \Rightarrow \lambda x{:}A.b : \Pi x{:}A.B", "Chapter 2"),
    ("app", r"f : \Pi x{:}A.B,\ a : A \Rightarrow f\,a : B[x{:=}a]", "Chapter 2"),
    ("conv", r"t : A,\ A \equiv B \Rightarrow t : B", "Chapter 7"),
    ("inductive", r"T,\ T.c,\ T.\mathrm{rec},\ \to_\iota", "Chapter 8"),
    ("δ", r"c := t \Rightarrow c \to_\delta t", "new"),
]
COLOR = {"F4": "muted", "Chapter 2": "series1", "Chapter 7": "series2", "Chapter 8": "ink", "new": "ink"}
assert {r[0] for r in RULES} >= {"sort", "var", "const", "Π", "λ", "app", "conv"}
assert {r[2] for r in RULES} == set(COLOR)

COLS, ROWS = 3, 3
BW, BH, GAP = (FULL - 0.06 - 2 * 0.06) / 3, 0.5, 0.06
assert len(RULES) == COLS * ROWS and all(fits(f, BW - 0.08, "scriptsize") for _, f, _ in RULES)
H = ROWS * BH + (ROWS - 1) * GAP + 0.1
ALT = ("Nine boxes in three rows, one for each rule of the calculus of inductive constructions, each with the name "
       "of the rule, its form and the place where it was first met. Sort u has the type Sort of u plus 1, from F4. "
       "The rules for variables, lambda and application come from Chapter 2. The rule for constants is new. The "
       "rule for Pi, with the level imax of u and v, and the conversion rule come from Chapter 7. Inductive types "
       "with their constructors, recursors and iota-steps come from Chapter 8. The delta-step, which unfolds a "
       "definition, is new.")


@figure("f7-cic-opening", size=(FULL, H), alt=ALT)
def opening(c):
    c.view(0, FULL, 0, H)
    for k, (name, form, origin) in enumerate(RULES):
        i, j = divmod(k, COLS)
        x0 = 0.03 + j * (BW + GAP)
        y1 = H - 0.05 - i * (BH + GAP)
        col = COLOR[origin]
        c.rounded_rect(x0, y1 - BH, x0 + BW, y1, 0.05, color=col, width=1.0 if origin == "new" else 0.5)
        c.text((x0 + 0.06, y1 - 0.12), name, pos="right", size="scriptsize", color=col)
        c.text((x0 + BW - 0.06, y1 - 0.12), origin, pos="left", size="scriptsize", color="muted")
        c.label((x0 + 0.04, y1 - 0.34), form, pos="right", gap=0, size="scriptsize", color="ink")
