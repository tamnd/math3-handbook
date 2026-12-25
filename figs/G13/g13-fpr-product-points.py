"""G13, Chapter 4, fig:fpr-product-points. The points of the plane over the pairs of points of two lines.

The points of each line are the closed points and the generic point, drawn as an open dot at the end. Over a pair of
closed points lies one closed point, over (a, eta) and (eta, b) lies the generic point of a line, and over (eta, eta) lie
the generic point of the plane and the generic points of the other curves.
"""

from mhb.figlib import FULL, figure, tint

A = (0.8, 2.0, 3.2)
B = (0.7, 1.6, 2.5)
L, H, E, F = 4.0, 3.1, 4.7, 3.75
LOW, LEFT = -0.9, -1.2

ALT = ("A line at the bottom and a line at the left, each with three closed points and an open dot at the end, the generic point. "
       "Above them is the plane with nine closed points, one over each pair. Open dots at the top and at the right are the generic "
       "points of the vertical and the horizontal lines. At the corner over the two generic points is a box with three open dots: "
       "the ideals (0), (x - y) and (y - x^2).")


@figure("g13-fpr-product-points", size=(FULL, 3.1), alt=ALT)
def product_points(c):
    c.path([(0, 0), (L, 0), (L, H), (0, H)], color="muted", width=0.6, closed=True, fill=tint("accent", 0.9), layer=0)
    for x in A:
        c.segment((x, LOW), (x, F), color="light", width=0.6, dash="dashed")
    for y in B:
        c.segment((LEFT, y), (E, y), color="light", width=0.6, dash="dashed")
    c.segment((E, LOW), (E, F - 0.3), color="light", width=0.6, dash="dashed")
    c.segment((LEFT, F), (E - 0.3, F), color="light", width=0.6, dash="dashed")
    c.segment((0, LOW), (L, LOW), color="ink", width=1.0)
    c.segment((LEFT, 0), (LEFT, H), color="ink", width=1.0)
    for x in A:
        c.point((x, LOW), color="ink", r=1.8)
        c.point((x, F), color="accent", hollow=True, r=2.6)
        for y in B:
            c.point((x, y), color="accent", r=1.8)
    for y in B:
        c.point((LEFT, y), color="ink", r=1.8)
        c.point((E, y), color="accent", hollow=True, r=2.6)
    c.point((E, LOW), color="ink", hollow=True, r=2.6)
    c.point((LEFT, F), color="ink", hollow=True, r=2.6)
    c.label((E, LOW), r"\eta", pos="right", gap=6)
    c.label((LEFT, F), r"\eta", pos="left", gap=6)
    c.label((A[1], LOW), "a", pos="below", gap=5)
    c.label((LEFT, B[1]), "b", pos="left", gap=5)
    x0, y0 = E - 0.3, F - 0.3
    c.path([(x0, y0), (x0 + 2.4, y0), (x0 + 2.4, y0 + 1.75), (x0, y0 + 1.75)], color="muted", width=0.7, closed=True, fill="white", layer=1)
    for i, name in enumerate(("(0)", "(x - y)", "(y - x^2)")):
        y = y0 + 1.45 - 0.58 * i
        c.point((E + 0.1, y), color="accent", hollow=True, r=2.6)
        c.label((E + 0.1, y), name, pos="right", size="footnotesize", gap=7)
    c.label((A[1], F), "(x - a)", pos="above", size="footnotesize", gap=6)
    c.label((E, B[1]), "(y - b)", pos="right", size="footnotesize", gap=7)
    c.label((A[1], B[1]), "(a, b)", pos="below right", size="footnotesize", gap=3)
