"""C17, Chapter 10, fig:hpbl-lax. Three classes of closed convex cones, nested, with the known results.

polyhedral cones in spectrahedral cones in hyperbolicity cones. Notes: derivative cones of polyhedral cones are
spectrahedral (Branden 2014); in three variables the two outer classes agree (Helton and Vinnikov 2007, conjectured
by Lax in 1958); powers of hyperbolic polynomials need not be determinants (Branden 2011); the generalized Lax
conjecture asks whether the two outer classes agree in general.
"""

from mhb.figlib import FILL, FULL, figure, tint

BOXES = [((0.1, 0.1, 4.7, 4.5), "hyperbolicity cones"), ((0.4, 0.4, 4.4, 3.6), "spectrahedral cones"),
         ((0.7, 0.7, 3.4, 2.6), "polyhedral cones")]
for (o, _), (i, _) in zip(BOXES, BOXES[1:]):
    assert o[0] < i[0] and o[1] < i[1] and i[2] < o[2] and i[3] < o[3]
NOTES = ["2014: derivative cones of polyhedral",
         "cones are spectrahedral.",
         "2007: in three variables the two outer",
         "classes agree (asked by Lax in 1958).",
         "2011: powers of hyperbolic polynomials",
         "need not be determinants.",
         "Open: do the two outer classes agree",
         "in general? (generalized Lax conjecture)"]
assert max(len(s) for s in NOTES) <= 41

ALT = ("Three nested rounded boxes: polyhedral cones inside spectrahedral cones inside hyperbolicity cones. "
       "Beside them four short notes: 2014, derivative cones of polyhedral cones are spectrahedral; 2007, in three "
       "variables the two outer classes agree, as Lax asked in 1958; 2011, powers of hyperbolic polynomials need "
       "not be determinants; open, the generalized Lax conjecture, whether the two outer classes agree in general.")


@figure("c17-hpbl-lax", size=(FULL, 2.4), alt=ALT)
def lax(a):
    a.view(0, 10.6, 0, 4.6)
    for k, ((x0, y0, x1, y1), name) in enumerate(BOXES):
        a.rounded_rect(x0, y0, x1, y1, 0.25, color="accent", width=0.8, fill=tint("accent", 0.92 - 0.08 * k),
                       layer=FILL)
        a.text((x0 + 0.2, y1 - 0.35), name, pos="right", size="footnotesize")
    for k, line in enumerate(NOTES):
        y = 4.2 - 0.42 * k - 0.2 * (k // 2)
        a.text((5.0, y), line, pos="right", size="footnotesize")
