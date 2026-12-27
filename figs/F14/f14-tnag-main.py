"""F14, Chapter 11, fig:tnag-main. The steps of the main theorem: the structure on the category and what it gives for B."""

from mhb.figlib import FULL, figure, style

STEPS = (
    ((r"\mathcal{C} \text{ abelian}", r"\omega \text{ exact, faithful}"), (r"\text{coalgebra } B", r"\Delta, \; \varepsilon")),
    ((r"X \otimes Y, \; I", ""), (r"\text{product, unit}", r"B \text{ bialgebra}")),
    ((r"\sigma_{X, Y}", ""), (r"ab = ba", "")),
    ((r"X^*", ""), (r"\text{antipode } S", "")),
)
ALT = ("Two rows of four boxes, with an arrow from each upper box to the box below. C abelian with omega exact and faithful "
       "gives the coalgebra B with Delta and epsilon. The tensor product X tensor Y and the unit I give the product and the "
       "unit, so B is a bialgebra. The symmetry sigma gives ab = ba. The dual X star gives the antipode S. Arrows go along the "
       "lower row to a last box with the group G and O(G) = B.")


@figure("f14-tnag-main", size=(FULL, 1.85), alt=ALT)
def main(a):
    w, h, step = 1.22, 0.55, 3.0
    for i, (above, below) in enumerate(STEPS):
        x = step * i
        for y, lines, color in ((2.1, above, "ink"), (0.0, below, "accent")):
            a.rounded_rect(x - w, y - h, x + w, y + h, 0.12, color=color, width=style.AXIS)
            if lines[1]:
                a.label((x, y + 0.23), lines[0], pos="center", size="footnotesize")
                a.label((x, y - 0.24), lines[1], pos="center", size="footnotesize")
            else:
                a.label((x, y), lines[0], pos="center", size="footnotesize")
        a.path([(x, 2.1 - h - 0.06), (x, h + 0.06)], color="ink", width=style.VECTOR, arrow="->")
        a.path([(x + w + 0.06, 0), (x + step - w - 0.06, 0)], color="accent", width=style.VECTOR, arrow="->")
    x = step * 4
    a.rounded_rect(x - w, -h, x + w, h, 0.12, color="accent", width=style.CURVE)
    a.label((x, 0.23), "G", pos="center", size="footnotesize")
    a.label((x, -0.24), r"\mathcal{O}(G) = B", pos="center", size="footnotesize")
