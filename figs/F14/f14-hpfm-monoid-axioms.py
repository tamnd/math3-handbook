"""F14, Chapter 4, fig:hpfm-monoid-axioms. The laws of a monoid, and the same pictures upside down for a comonoid.

The program checks the laws on Sweedler's algebra, which has a product and a coproduct.
"""

from mhb.figlib import FULL, figure

from _hopf14 import LAP, dot, equal, ring, sweedler
from _strings14 import strand, turn

H = sweedler()
assert equal(H, 3, [(0, "mu"), (0, "mu")], [(1, "mu"), (0, "mu")])
assert equal(H, 1, [(0, "eta"), (0, "mu")], [], [(1, "eta"), (0, "mu")])
assert equal(H, 1, [(0, "Delta"), (0, "Delta")], [(0, "Delta"), (1, "Delta")])
assert equal(H, 1, [(0, "Delta"), (0, "eps")], [], [(0, "Delta"), (1, "eps")])

ALT = ("Two rows of pictures with strands. Upper row, associative law: three strands from above, where the left two meet "
       "first and then the third one, equal to the mirror image, where the right two meet first. Then the unit laws: a "
       "strand with a ring at its upper end meets a second strand from the left, equal to one straight strand, equal to "
       "the mirror image. The lower row shows the same pictures upside down.")

TOP, D = 1.9, 0.6                                      # the height of a picture, and the distance of two strands


@figure("f14-hpfm-monoid-axioms", size=(FULL, 2.55), alt=ALT)
def monoid_axioms(a):
    def row(y0, s):
        """The row of pictures between the heights y0 and y0 + s TOP, upside down for s = -1."""
        at = lambda x, y: (x, y0 + s * y)

        def line(*pts):
            strand(a, [at(*p) for p in pts])

        def meet(x0, x1, y):
            strand(a, [at(*p) for p in [(x0, y + LAP)] + turn(x0, x1, y, -0.35) + [(x1, y + LAP)]])
            dot(a, at((x0 + x1) / 2, y - 0.35))
            return (x0 + x1) / 2

        def tree(x, d):
            """Three strands from above; d = 1 if the left two meet first, d = -1 for the mirror image."""
            u, v, w = x, x + d * D, x + 2 * d * D
            line((u, TOP), (u, 1.5))
            line((v, TOP), (v, 1.5))
            m = meet(u, v, 1.5)
            line((m, 1.15), (m, 0.85))
            line((w, TOP), (w, 0.85))
            line((meet(m, w, 0.85), 0.5), (m + (w - m) / 2, 0.0))

        def unit(x, d):
            """A strand from above at x, and a unit on its left (d = -1) or on its right (d = 1)."""
            line((x, TOP), (x, 1.05))
            line((x + d * D, 1.3), (x + d * D, 1.05))
            m = meet(x, x + d * D, 1.05)
            line((m, 0.7), (m, 0.0))
            ring(a, at(x + d * D, 1.3))

        def equals(x):
            a.label(at(x, TOP / 2), "=", pos="center", size="small")

        tree(0.0, 1)
        equals(1.75)
        tree(3.5, -1)
        unit(6.0, -1)
        equals(6.6)
        line((7.1, TOP), (7.1, 0.0))
        equals(7.6)
        unit(8.2, 1)

    row(2.7, 1)
    row(1.9, -1)
