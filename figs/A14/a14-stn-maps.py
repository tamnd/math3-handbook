"""A14, Chapter 3, fig:stn-maps. A homomorphism h from A to B above, and its dual map h* from S(B) to S(A) below,
with the basic set hat a of S(A) and its inverse image hat h(a) in S(B). Checked by eye: the arrows go A to B and
S(B) to S(A), and each basic set lies in its space."""

from mhb.figlib import figure, tint

ALT = ("Top: A, an arrow labelled h, B. Bottom: two boxes, S(A) on the left and S(B) on the right, with an arrow "
       "labelled h star from S(B) to S(A). A shaded part of S(A) is labelled hat a, and a shaded part of S(B) is "
       "labelled hat h(a), its inverse image.")


@figure("a14-stn-maps", size=(4.2, 1.9), alt=ALT)
def maps(c):
    c.label((0.8, 2.1), "A", pos="center", size="small")
    c.label((4.2, 2.1), "B", pos="center", size="small")
    c.arrow((1.2, 2.1), (3.8, 2.1), width=0.5, label="h", pos="above", at=0.5)
    for x0, name, sub in ((0, "S(A)", r"\widehat{a}"), (3.4, "S(B)", r"\widehat{h(a)}")):
        c.rounded_rect(x0, 0, x0 + 1.6, 1.3, 0.15, color="ink", width=0.6)
        c.rounded_rect(x0 + 0.25, 0.2, x0 + 1.1, 0.75, 0.1, color="accent", width=0.5, fill=tint("accent", 0.85))
        c.label((x0 + 0.67, 0.47), sub, pos="center", size="scriptsize", color="accent")
        c.label((x0 + 0.8, 1.3), name, pos="above", size="scriptsize")
    c.arrow((3.3, 0.65), (1.7, 0.65), width=0.5, label="h^*", pos="above", at=0.5)
