"""N3, Chapter 4, fig:cpt-no-subcover.

The open intervals U_n = (1/n, 2) cover (0, 1], since each x > 0 has 1/n < x for large n. Each finite family
U_(n_1), ..., U_(n_k) is the interval (1/N, 2) with N the largest n_i, which misses the points of (0, 1/N]. So the
cover has no finite subcover.

The method: the figure draws U_1, ..., U_6 as bars above the line, each starting at its open left end 1/n, and the
interval (0, 1] with a hollow point at 0.
"""

from mhb.figlib import FULL, figure

NS = [1, 2, 3, 4, 6, 10]
ALT = ("A number line from 0 to 1.5, with the interval from 0 to 1 drawn thick, an open circle at 0 and a filled "
       "dot at 1. Above it are six bars, one above the other. They all reach past 1 to the right, and their left "
       "ends are at 1, 1/2, 1/3, 1/4, 1/6 and 1/10, drawn as open circles. The left ends crowd towards 0 but never "
       "reach it.")


@figure("n3-cpt-no-subcover", size=(FULL, 1.7), alt=ALT)
def nosub(c):
    c.view(-0.12, 1.55, -0.2, 0.42)
    c.number_line(0, 1.5, step=0.5, over=0.05, arrows="->")
    c.segment((0, 0), (1, 0), color="accent", width=2.0)
    c.point((0, 0), color="accent", hollow=True, r=1.8)
    c.point((1, 0), color="accent", r=1.8)
    for i, n in enumerate(NS):
        y = 0.07 + 0.055 * i
        c.segment((1 / n, y), (1.45, y), color="ink", width=1.0)
        c.point((1 / n, y), color="ink", hollow=True, r=1.3)
        c.label((1.45, y), f"U_{{{n}}}", pos="right", size="scriptsize")
