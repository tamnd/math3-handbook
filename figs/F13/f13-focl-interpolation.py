"""F13, Chapter 2, fig:focl-interpolation. The languages of the two sentences of ex:focl-order, their common part, and the
two interpolants between the sentences."""

from mhb.figlib import FULL, figure

A = r"\exists x \, (P(x) \wedge \forall y \; x \leq y)"
B = r"\forall y \, \exists x \, (x \leq y \vee Q(y))"
C1, C2 = r"\exists x \, \forall y \; x \leq y", r"\forall y \, \exists x \; x \leq y"

ALT = ("Two boxes that overlap. The left box is the language of A with the symbol P, the right box is the language of "
       "B with the symbol Q, and the common part has the order symbol only. In the left box is the sentence A: some x "
       "with P(x) is below or equal to all y. In the common part are two sentences: the upper one says that there is a "
       "least element, the lower one says that each y has some x below or equal to it. In the right box is B: for each "
       "y there is x with x below or equal to y, or Q(y). Arrows lead from A to the first interpolant, from there down "
       "to the second one, and from the second one to B.")


@figure("f13-focl-interpolation", size=(FULL, 1.75), alt=ALT)
def interpolation(c):
    W, H = (FULL - 0.12) * 2.54, (1.75 - 0.12) * 2.54
    c.view(0, W, 0, H)
    l, r = 4.75, W - 4.75
    c.rounded_rect(0.1, 0.1, r, H - 0.65, 0.25, color="muted", width=0.8)
    c.rounded_rect(l, 0.25, W - 0.1, H - 0.5, 0.25, color="accent", width=0.8, dash="dashed")
    c.text((2.4, H - 0.3), r"language of $A$: $P$ and $\leq$", size="footnotesize", color="muted")
    c.text((W - 2.4, H - 0.3), r"language of $B$: $Q$ and $\leq$", size="footnotesize", color="accent")
    c.text((W / 2, H - 0.3), r"common: $\leq$", size="footnotesize")
    y1, y2 = 2.55, 0.95
    c.label((2.3, y1), A, pos="center", size="small")
    c.label((W - 2.2, y2), B, pos="center", size="small")
    c.label((W / 2, y1), C1, pos="center", size="small")
    c.label((W / 2, y2), C2, pos="center", size="small")
    c.arrow((4.35, y1), (W / 2 - 1.35, y1))
    c.arrow((W / 2, y1 - 0.35), (W / 2, y2 + 0.35))
    c.arrow((W / 2 + 1.35, y2), (W - 4.15, y2))
