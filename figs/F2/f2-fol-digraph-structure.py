"""F2, Chapter 5, fig:fol-digraph-structure. The structure G for the language {E}: the universe {a, b, c, d} with the
four edges (a, b), (b, c), (c, a) and (d, a).

The program checks the facts of the text about G: the edges form one directed cycle a, b, c and one edge into it, G
has no 2-cycle, and each element with an edge in has an edge out.
"""

import math

from mhb.figlib import WIDE, figure

U = "abcd"
E = {("a", "b"), ("b", "c"), ("c", "a"), ("d", "a")}
assert not any((y, x) in E for x, y in E)
assert all(any((x, y) in E for y in U) for x in U if any((y, x) in E for y in U))

POS = {"a": (3.2, 2.0), "b": (5.0, 3.4), "c": (5.0, 0.6), "d": (0.9, 2.0)}
RAD = 0.3

ALT = ("A directed graph with four nodes a, b, c, d. There are arrows from a to b, from b to c and from c to a, which "
       "form a triangle, and one arrow from d to a.")

H_IN = 1.75


@figure("f2-fol-digraph-structure", size=(WIDE, H_IN), alt=ALT)
def digraph(c):
    W, H = (WIDE - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    for x, y in sorted(E):
        (x0, y0), (x1, y1) = POS[x], POS[y]
        d = math.hypot(x1 - x0, y1 - y0)
        ux, uy = (x1 - x0) / d, (y1 - y0) / d
        c.path([(x0 + (RAD + 0.05) * ux, y0 + (RAD + 0.05) * uy), (x1 - (RAD + 0.08) * ux, y1 - (RAD + 0.08) * uy)],
               color="ink", width=0.6, arrow="->")
    for v, p in POS.items():
        c.circle(p, RAD, color="ink", width=0.5, fill="white")
        c.label(p, v, pos="center")
    c.label((6.6, 3.4), r"\mathfrak{G}", pos="center")
