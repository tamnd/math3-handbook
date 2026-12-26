"""F14, Chapter 7, fig:enrc-composition. The associative law of an enriched category as a pentagon.

The program checks the law for the base of the vector spaces, with matrices over the integers as hom objects.
"""

import random

from mhb.figlib import FULL, figure

from _f14 import Diagram


def mul(P, Q):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*Q)] for row in P]


R = random.Random(7)
mat = lambda m, n: [[R.randint(-9, 9) for _ in range(n)] for _ in range(m)]
for _ in range(50):
    ab, bc, cd = mat(3, 2), mat(4, 3), mat(2, 4)
    assert mul(mul(cd, bc), ab) == mul(cd, mul(bc, ab))

ALT = ("A diagram with five objects. In the upper row an arrow alpha goes from (cd bc) ab at the left to cd (bc ab) at "
       "the right. From the left object an arrow M times 1 goes down to bd ab, and from the right object an arrow "
       "1 times M goes down to cd ac. From both of these an arrow M goes to the object ad at the bottom.")


@figure("f14-enrc-composition", size=(FULL, 2.3), alt=ALT)
def composition(c):
    d = Diagram(c)
    d.obj("l", (0.0, 2.6), r"(cd \otimes bc) \otimes ab")
    d.obj("r", (5.2, 2.6), r"cd \otimes (bc \otimes ab)")
    d.obj("bd", (0.0, 1.2), r"bd \otimes ab")
    d.obj("ac", (5.2, 1.2), r"cd \otimes ac")
    d.obj("ad", (2.6, 0.0), "ad")
    d.arr("l", "r", r"\alpha")
    d.arr("l", "bd", r"M \otimes 1", side="right", color="series1")
    d.arr("bd", "ad", "M", side="right", color="series1")
    d.arr("r", "ac", r"1 \otimes M", color="series2")
    d.arr("ac", "ad", "M", color="series2")
