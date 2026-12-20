"""F7, Chapter 10, fig:univ-opening. The universes Prop, Type and Type 1 of Lean with some of their types.

The program computes the universe of each sample type by the rule of def:univ-imax, with f7univ.univ, and puts the
type in the band of that universe. It checks that ∀ p : Prop, p → p lands in Prop and ∀ α : Type, α → α in Type 1.
"""

from f7univ import NAT, PROP, TYPE, arrow, univ

from mhb.figlib import FULL, figure

SAMPLES = [
    (r"\forall p : \mathrm{Prop},\ p \to p", ("pi", "p", PROP, arrow(("var", "p"), ("var", "p")))),
    (r"\mathbb{N}", NAT),
    (r"\mathbb{N} \to \mathrm{Prop}", arrow(NAT, PROP)),
    (r"\mathrm{Bool}", ("const", "Bool")),
    (r"\mathrm{Type}", TYPE),
    (r"\forall \alpha : \mathrm{Type},\ \alpha \to \alpha", ("pi", "a", TYPE, arrow(("var", "a"), ("var", "a")))),
]
LEVEL = {lab: univ(t) for lab, t in SAMPLES}
assert [LEVEL[lab] for lab, _ in SAMPLES] == [0, 1, 1, 1, 2, 2]
NAMES = [r"\mathrm{Prop}", r"\mathrm{Type}", r"\mathrm{Type}\ 1"]

H = 2.3
ALT = ("Three horizontal bands stacked from the bottom, named Prop, Type and Type 1, with vertical dots above. The "
       "band Prop holds for all p in Prop, p implies p. The band Type holds N, N to Prop and Bool. The band Type 1 "
       "holds Type and for all alpha in Type, alpha to alpha. Arrows on the right go from each band to the band "
       "above, marked with a colon, and the note: a term of the next.")


@figure("f7-univ-opening", size=(FULL, H), alt=ALT)
def opening(c):
    c.view(0, FULL, 0, H)
    x0, x1, h, gap = 0.9, 4.1, 0.5, 0.18
    ys = [0.1 + i * (h + gap) for i in range(3)]
    for i, y in enumerate(ys):
        c.rounded_rect(x0, y, x1, y + h, 0.08, color="muted", width=0.5)
        c.label((x0 - 0.08, y + h / 2), NAMES[i], pos="left", size="footnotesize", gap=0)
        row = [lab for lab, _ in SAMPLES if LEVEL[lab] == i]
        for j, lab in enumerate(row):
            x = x0 + (x1 - x0) * (j + 1) / (len(row) + 1)
            c.label((x, y + h / 2), lab, pos="center", size="footnotesize",
                    color="series1" if "forall" in lab else "ink")
        if i < 2:
            c.arrow((x1 + 0.25, y + h / 2 + 0.05), (x1 + 0.25, ys[i + 1] + h / 2 - 0.05), color="muted", width=0.5)
            c.label((x1 + 0.3, (y + ys[i + 1] + h) / 2), ":", pos="right", size="footnotesize", color="muted", gap=0)
    c.text((x1 + 0.45, ys[2] + h / 2), "a term of", pos="right", size="scriptsize", color="muted")
    c.text((x1 + 0.45, ys[2] + h / 2 - 0.16), "the next", pos="right", size="scriptsize", color="muted")
    c.label(((x0 + x1) / 2, ys[2] + h + 0.08), r"\vdots", pos="above", size="footnotesize", color="muted", gap=0)
