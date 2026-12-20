"""F7, Chapter 10, fig:univ-prop. Where a Π-type lands: up the tower over Type, down to Prop when the body is Prop.

For each of three types the program takes the sort over which the variable ranges and the universe of the whole
Π-type, computed with f7univ.univ, and draws an arrow from the first band to the second. It checks that the arrow goes
up for ∀ α : Type, α → α, down for ∀ α : Type, Nonempty α → Nonempty α, and stays in Prop for ∀ p : Prop, p → p.
"""

from f7univ import PROP, TYPE, arrow, univ

from mhb.figlib import FULL, figure

ID_TYPE = ("pi", "a", TYPE, arrow(("var", "a"), ("var", "a")))
NONEMPTY = ("pi", "a", TYPE, arrow(("prop", "Nonempty a"), ("prop", "Nonempty a")))
ID_PROP = ("pi", "p", PROP, arrow(("var", "p"), ("var", "p")))
PANELS = [
    [(r"\forall \alpha : \mathrm{Type},\ \alpha \to \alpha", ID_TYPE)],
    [(r"\forall \alpha : \mathrm{Type},\ \mathrm{Nonempty}\ \alpha \to \mathrm{Nonempty}\ \alpha", NONEMPTY),
     (r"\forall p : \mathrm{Prop},\ p \to p", ID_PROP)],
]
MOVES = [[(t[2][1], univ(t)) for _, t in panel] for panel in PANELS]
assert MOVES == [[(1, 2)], [(1, 0), (0, 0)]]
NAMES = [r"\mathrm{Prop}", r"\mathrm{Type}", r"\mathrm{Type}\ 1"]

H = 2.1
ALT = ("Two copies of the bands Prop, Type and Type 1, stacked from the bottom. Left: an arrow goes up from the band "
       "Type, where alpha ranges, to the band Type 1, which holds for all alpha in Type, alpha to alpha. Right: an "
       "arrow goes down from the band Type to the band Prop, which holds for all alpha in Type, Nonempty alpha to "
       "Nonempty alpha, and a loop on the band Prop marks for all p in Prop, p to p, which stays in Prop. Each "
       "arrow is labelled: the variable, then the type.")


@figure("f7-univ-prop", size=(FULL, H), alt=ALT)
def prop(c):
    c.view(0, FULL, 0, H)
    h, gap = 0.42, 0.2
    ys = [0.08 + i * (h + gap) for i in range(3)]
    for k, (x0, x1) in enumerate([(0.75, 2.45), (2.7, 5.25)]):
        for i, y in enumerate(ys):
            c.rounded_rect(x0, y, x1, y + h, 0.08, color="muted", width=0.5)
            if k == 0:
                c.label((x0 - 0.06, y + h / 2), NAMES[i], pos="left", size="footnotesize", gap=0)
        two = len(PANELS[k]) == 2
        for j, ((lab, _), (a, b)) in enumerate(zip(PANELS[k], MOVES[k])):
            xa = x0 + 0.15 + 0.22 * j
            if a == b:
                ctr = (xa, ys[a] + h / 2)
                c.arc(ctr, 0.09, 120, 420, color="series1", width=0.6, arrow="->")
            else:
                pb = (xa, ys[b] + 0.04) if b > a else (xa, ys[b] + h - 0.04)
                c.arrow((xa, ys[a] + h / 2), pb, color="series1", width=0.6)
                c.point((xa, ys[a] + h / 2), color="series1", r=1.3)
            yl = ys[b] + h / 2 + ((0.1 if j == 0 else -0.1) if two else 0)
            c.label((x0 + 0.5, yl), lab, pos="right", size="scriptsize", gap=0)
    c.text((1.6, H - 0.02), "variable in Type: up", pos="below", size="scriptsize", color="muted")
    c.text((3.97, H - 0.02), "body in Prop: down to Prop", pos="below", size="scriptsize", color="muted")
