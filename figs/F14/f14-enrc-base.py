"""F14, Chapter 7, fig:enrc-base. Change of base along a lax monoidal functor F, and the case of the square root.

The program checks the two steps of the square root: 3 + 4 >= 5 is the structure map, and it keeps the order.
"""

from math import isqrt

from mhb.figlib import FULL, figure

from _f14 import Diagram

ab, bc, ac = 9, 16, 25
root = {n: isqrt(n) for n in (ab, bc, ac)}
assert all(r * r == n for n, r in root.items())
assert bc + ab >= ac and root[bc] + root[ab] == 7 and root[ac] == 5

ALT = ("Two diagrams of the same shape. Left: the upper row is an arrow M from bc times ab to ac. The lower row is an "
       "arrow phi from F(bc) F(ab) to F(bc times ab), and an arrow F(M) on to F(ac). Dashed arrows F go down from the "
       "upper row to the lower row. Right: the upper row says 16 + 9 at least 25, and the lower row says "
       "4 + 3 at least root of 16 + 9 at least 5. Dashed arrows with a root sign go down.")


@figure("f14-enrc-base", size=(FULL, 1.75), panels=2, ratios=(1.35, 1.0), alt=ALT)
def base(a, b):
    d = Diagram(a)
    d.obj("p", (2.65, 1.5), r"bc \otimes ab")
    d.obj("q", (4.9, 1.5), "ac")
    d.obj("1", (0.0, 0.0), r"F(bc) \otimes F(ab)")
    d.obj("2", (2.65, 0.0), r"F(bc \otimes ab)")
    d.obj("3", (4.9, 0.0), "F(ac)")
    d.arr("p", "q", "M")
    d.arr("1", "2", r"\varphi", color="accent")
    d.arr("2", "3", "F(M)", color="accent")
    d.arr("p", "2", "F", dash="dashed", color="muted")
    d.arr("q", "3", "F", dash="dashed", color="muted")
    a.caption = "a lax functor F"
    e = Diagram(b)
    e.obj("p", (1.75, 1.5), f"{bc} + {ab}")
    e.obj("q", (3.7, 1.5), str(ac))
    e.obj("1", (0.0, 0.0), f"{root[bc]} + {root[ab]}")
    e.obj("2", (1.75, 0.0), rf"\sqrt{{{bc} + {ab}}}")
    e.obj("3", (3.7, 0.0), str(root[ac]))
    for y, x in ((1.5, 2.8), (0.0, 0.8), (0.0, 2.8)):
        b.label((x, y), r"\ge", pos="center", size="small", color="ink" if y else "accent")
    e.arr("p", "2", r"\sqrt{\phantom{x}}", dash="dashed", color="muted")
    e.arr("q", "3", r"\sqrt{\phantom{x}}", dash="dashed", color="muted")
    b.caption = "the square root"
