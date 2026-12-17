"""F6, Chapter 1, fig:cat-divisors. The divisors of 12 under divisibility as a category.

The six divisors are the objects, one level for each number of prime factors. There is one morphism from d to e
when d divides e. The solid arrows are the seven arrows of the Hasse diagram; the faint dashed arrows are the five
composites that skip a level; the six identities are not drawn. The program finds the arrows from divisibility and
checks the counts: 6 objects, 18 morphisms, of which 7 are covers and 5 are other composites.
"""

from mhb.figlib import WIDE, figure

from _f6 import Diagram, poset_morphisms

DIV = [d for d in range(1, 13) if 12 % d == 0]
MOR = poset_morphisms(DIV, lambda d, e: e % d == 0)
PROPER = [(d, e) for d, e in MOR if d != e]
COVER = [(d, e) for d, e in PROPER if not any((d, m) in PROPER and (m, e) in PROPER for m in DIV)]
OTHER = [m for m in PROPER if m not in COVER]
assert (len(DIV), len(MOR), len(COVER), len(OTHER)) == (6, 18, 7, 5)
# In a preorder every two morphisms with the same ends are equal, so each composite is the arrow of its ends.
for (d, e) in PROPER:
    for (e2, f) in PROPER:
        if e2 == e:
            assert (d, f) in MOR

# One row for each number of prime factors, counted with multiplicity.
AT = {1: (0.0, 0.0), 2: (-0.9, 0.8), 3: (0.9, 0.8), 4: (-0.9, 1.6), 6: (0.9, 1.6), 12: (0.0, 2.4)}
assert sorted(AT) == DIV

ALT = ("A Hasse diagram with 1 at the bottom, 2 and 3 above it, 4 above 2, 6 above 3, and 12 at the top. Solid "
       "arrows go up from 1 to 2, 1 to 3, 2 to 4, 2 to 6, 3 to 6, 4 to 12 and 6 to 12. Faint dashed arrows go from "
       "1 to 4, 1 to 6, 1 to 12, 2 to 12 and 3 to 12.")


@figure("f6-cat-divisors", size=(WIDE, 2.0), alt=ALT)
def divisors(c):
    d = Diagram(c)
    for k, p in AT.items():
        d.obj(str(k), p)
    for a, b in COVER:
        d.arr(str(a), str(b))
    for a, b in OTHER:
        d.arr(str(a), str(b), color="muted", dash="dashed", width=0.5)
