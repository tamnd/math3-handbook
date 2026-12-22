"""N13, Chapter 4, fig:hcz-type. The bounds of a Calderon-Zygmund operator on the diagonal of the type diagram.

The points (1/p, 1/p) with 0 < 1/p < 1 are strong bounds (thm:hcz-weak). The point 1/2 is the hypothesis. At the end points there are
other spaces.
"""

from mhb.figlib import FULL, figure

ALT = ("A square with the axes 1/p and 1/q and a thick diagonal from the lower left to the upper right corner. Its middle point "
       "is black and its two end points are open. The labels at the upper right end are weak L^1 and Hardy space to L^1, "
       "and the label at the lower left end is L-infinity to BMO.")


@figure("n13-hcz-type", size=(FULL * 0.72, 2.3), alt=ALT)
def kind(c):
    c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="light", width=0.7)
    c.axes(0, 1, 0, 1, xlabel=r"\tfrac1p", ylabel=r"\tfrac1q", xticks=[0.5, 1], xticklabels=[r"\tfrac12", "1"],
           yticks=[0.5, 1], yticklabels=[r"\tfrac12", "1"], over=0.12, zero="0")
    c.helper((0.5, 0), (0.5, 0.5))
    c.segment((0, 0), (1, 1), color="accent", width=2.0)
    c.point((0.5, 0.5), color="ink", r=2.4)
    c.label((0.5, 0.5), r"L^2 \to L^2", pos="below right", size="footnotesize", gap=3)
    for p in ((0, 0), (1, 1)):
        c.point(p, color="accent", hollow=True, r=2.2)
    c.label((1, 1), r"L^1 \to L^{1,\infty}", pos="right", size="footnotesize", gap=5)
    c.label((1, 0.86), r"H^1 \to L^1", pos="right", size="footnotesize", gap=5)
    c.label((0.08, 0.08), r"L^\infty \to \mathrm{BMO}", pos="right", size="footnotesize", gap=3)
