"""F14, Chapter 7, fig:enrc-two-readings. A triangle of morphisms and a triangle of distances.

Two morphisms from x to y and three from y to z give six pairs. The distances 2 and 3 give the bound 5.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f14 import Diagram

F, G = ["f1", "f2"], ["g1", "g2", "g3"]
assert len(list(product(G, F))) == 6
assert 3 + 2 == 5

ALT = ("Two triangles with the corners x at the left, y at the top and z at the right. In the left triangle two "
       "arrows go from x to y and three arrows from y to z, and one arrow at the bottom from x to z has the label "
       "6 pairs. In the right triangle the arrow from x to y has the label 2, the arrow from y to z the label 3, "
       "and the arrow at the bottom from x to z the label at most 5.")


def corners(c):
    d = Diagram(c)
    d.obj("x", (0.0, 0.0), "x")
    d.obj("y", (1.7, 1.7), "y")
    d.obj("z", (3.4, 0.0), "z")
    return d


@figure("f14-enrc-two-readings", size=(FULL, 1.85), panels=2, alt=ALT)
def two_readings(a, b):
    d = corners(a)
    for k in (-1, 1):
        d.arr("x", "y", color="series1", shift=0.08 * k)
    for k in (-1, 0, 1):
        d.arr("y", "z", color="series2", shift=0.13 * k)
    d.arr("x", "z", r"\text{6 pairs}", side="right")
    a.caption = "composition"
    e = corners(b)
    e.arr("x", "y", "2", color="series1")
    e.arr("y", "z", "3", color="series2")
    e.arr("x", "z", r"\le 2 + 3 = 5", side="right")
    b.caption = "triangle inequality"
