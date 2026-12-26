"""F14, Chapter 8, fig:cody-wedge. The wedge condition of an end, and the map from another wedge.

The program draws the diagram. As a check it computes an end of sets, for the category with one arrow 0 -> 1 and
T(c, c') the maps from F(c) to F(c'), and finds that a wedge is a commuting pair.
"""

from itertools import product

from mhb.figlib import FULL, figure

from _f14 import Diagram

F = (0, 0, 1)                                    # the map F(0) -> F(1) with three and two elements
END = [(u, v) for u in product(range(3), repeat=3) for v in product(range(2), repeat=2)
       if all(F[u[x]] == v[F[x]] for x in range(3))]
assert ((0, 1, 2), (0, 1)) in END and len(END) == (4 + 1) * (2 + 1)

ALT = ("A commutative square with the end of T at the upper left, T(c, c) at the upper right, T(c', c') at the lower "
       "left and T(c, c') at the lower right. The maps from the end are w for c and w for c'. The other two maps are "
       "T(c, f) down and T(f, c') to the right. The object e lies outside, above and left of the end. Bent arrows v "
       "for c and v for c' go from e to T(c, c) and to T(c', c'), and a dashed arrow u goes from e to the end.")


@figure("f14-cody-wedge", size=(FULL, 2.3), alt=ALT)
def wedge(c):
    d = Diagram(c)
    d.obj("e", (-2.2, 2.9), "e")
    d.obj("E", (0, 1.7), r"\int_c T(c, c)")
    d.half["E"] = (0.55, 0.26)
    d.obj("cc", (3.4, 1.7), "T(c, c)")
    d.obj("dd", (0, 0), "T(c', c')")
    d.obj("cd", (3.4, 0), "T(c, c')")
    d.arr("E", "cc", "w_c", side="right")
    d.arr("E", "dd", "w_{c'}", side="left")
    d.arr("cc", "cd", "T(c, f)")
    d.arr("dd", "cd", "T(f, c')", side="right")
    d.arr("e", "cc", "v_c", bend=0.16, color="accent")
    d.arr("e", "dd", "v_{c'}", bend=-0.22, side="right", color="accent")
    d.arr("e", "E", "u", dash="dashed", color="accent")
