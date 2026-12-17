"""F6, Chapter 1, fig:cat-monoid. The group Z/3 as a category with one object.

Left: one object, written *, and one loop for each element 0, 1 and 2 of Z/3. The loop 0 is the identity. Right:
the table of composition, in which the loop in the row is done after the loop in the column. The program builds
the table from addition modulo 3, and checks the axioms of a category on it: the composite is associative and 0 is
an identity on both sides. It also checks that each loop has an inverse, so the category is a groupoid.
"""

from itertools import product

from mhb.figlib import WIDE, figure

from _f6 import Diagram

N = 3
TABLE = {(g, f): (g + f) % N for g, f in product(range(N), repeat=2)}
for h, g, f in product(range(N), repeat=3):
    assert TABLE[h, TABLE[g, f]] == TABLE[TABLE[h, g], f]
assert all(TABLE[0, f] == f == TABLE[f, 0] for f in range(N))
assert all(any(TABLE[g, f] == 0 for g in range(N)) for f in range(N))

ALT = ("Left: one dot labelled star with three loops labelled 0, 1 and 2. Right: a three by three table with rows "
       "and columns 0, 1, 2 and entries the sums modulo 3: row 0 is 0 1 2, row 1 is 1 2 0, row 2 is 2 0 1.")


@figure("f6-cat-monoid", size=(WIDE, 1.5), panels=2, ratios=(1, 1), share=False, alt=ALT)
def monoid(a, b):
    d = Diagram(a)
    d.obj("*", (0.0, 0.0), r"\ast")
    d.loop("*", "0", angle=90.0, r=0.15, color="muted")
    d.loop("*", "1", angle=-30.0, r=0.15, color="accent")
    d.loop("*", "2", angle=210.0, r=0.15, color="accent")
    a.caption = r"$\mathsf{B}(\mathbb{Z}/3)$"
    s = 0.45
    b.label((-s, s), r"\circ", pos="center")
    for i in range(N):
        b.label(((i) * s, s), str(i), pos="center", color="muted")
        b.label((-s, -i * s), str(i), pos="center", color="muted")
        for j in range(N):
            b.label((j * s, -i * s), str(TABLE[i, j]), pos="center")
    b.path([(-1.5 * s, 0.5 * s), (2.5 * s, 0.5 * s)], color="light", width=0.6)
    b.path([(-0.5 * s, 1.5 * s), (-0.5 * s, -2.5 * s)], color="light", width=0.6)
    b.caption = "the composites"
