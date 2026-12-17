"""F6, Chapter 1, fig:cat-opposite. The category 3 and its opposite.

Left: the category 3 of the order 0 < 1 < 2, with the morphisms a: 0 → 1, b: 1 → 2 and the composite b ∘ a.
Right: its opposite, with the same objects and every arrow reversed; the composite of a^op and b^op there is
a^op ∘ b^op = (b ∘ a)^op. The program builds both categories as sets of pairs and checks that reversing every pair
of 3 gives the category of the reverse order 2 < 1 < 0, and that reversing twice gives 3 back.
"""

from mhb.figlib import FULL, figure

from _f6 import Diagram, poset_morphisms

THREE = set(poset_morphisms([0, 1, 2], lambda x, y: x <= y))
OPP = {(y, x) for x, y in THREE}
assert OPP == set(poset_morphisms([0, 1, 2], lambda x, y: x >= y))
assert {(y, x) for x, y in OPP} == THREE

ALT = ("Two panels with dots 0, 1 and 2 in a row. Left: arrows a from 0 to 1 and b from 1 to 2, and a bent arrow "
       "b after a from 0 to 2. Right: arrows a op from 1 to 0 and b op from 2 to 1, and a bent arrow from 2 to 0 "
       "labelled a op after b op.")


@figure("f6-cat-opposite", size=(FULL, 1.0), panels=2, alt=ALT)
def opposite(pa, pb):
    d = Diagram(pa)
    for k in range(3):
        d.obj(str(k), (1.2 * k, 0.0), str(k), dot=True)
    d.arr("0", "1", "a", side="right", offset=0.0)
    d.arr("1", "2", "b", side="right")
    d.arr("0", "2", r"b \circ a", bend=0.25, color="accent")
    pa.caption = r"$\mathsf{3}$"
    e = Diagram(pb)
    for k in range(3):
        e.obj(str(k), (1.2 * k, 0.0), str(k), dot=True)
    e.arr("1", "0", r"a^{\mathrm{op}}", side="left")
    e.arr("2", "1", r"b^{\mathrm{op}}", side="left")
    e.arr("2", "0", r"a^{\mathrm{op}} \circ b^{\mathrm{op}}", bend=-0.25, side="left", color="accent")
    pb.caption = r"$\mathsf{3}^{\mathrm{op}}$"
