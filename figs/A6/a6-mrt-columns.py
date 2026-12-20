"""A6, Chapter 14, fig:mrt-columns. A module over M_2(k) as two copies of one vector space.

Two boxes side by side: V = E_11 N on the left and E_22 N = E_21 V on the right. An arrow E_21 goes from the left box
to the right box, and an arrow E_12 comes back. Under the boxes, the case N = k^2: the line k e_1 and the line k e_2.
The program checks in M_2(Q) the identities used in the text: E_21 E_11 = E_22 E_21 (so E_21 maps E_11 N into E_22 N),
E_12 E_21 = E_11 and E_21 E_12 = E_22 (so the two maps are inverse on these parts), and that on N = k^2 the image of
E_11 is the line through e_1 and E_21 e_1 = e_2.
"""

import numpy as np

from mhb.figlib import FULL, figure


def unit(i, j):
    e = np.zeros((2, 2), dtype=int)
    e[i - 1, j - 1] = 1
    return e


E11, E12, E21, E22 = unit(1, 1), unit(1, 2), unit(2, 1), unit(2, 2)
assert (E21 @ E11 == E22 @ E21).all()
assert (E12 @ E21 == E11).all() and (E21 @ E12 == E22).all()
assert (E11 + E22 == np.eye(2, dtype=int)).all() and not (E11 @ E22).any()
e1, e2 = np.array([1, 0]), np.array([0, 1])
assert (E11 @ e1 == e1).all() and not (E11 @ e2).any()
assert (E21 @ e1 == e2).all() and (E12 @ e2 == e1).all()

ALT = ("Two rounded boxes side by side. The left box is labelled V equals E 11 N, the right box E 22 N equals E 21 V. "
       "An upper arrow marked E 21 goes from left to right, and a lower arrow marked E 12 goes from right to left. "
       "Under the left box stands k e 1, under the right box k e 2, the case N equals k squared.")


@figure("a6-mrt-columns", size=(FULL, 1.6), alt=ALT)
def columns(c):
    for x0, lab, sub in ((0.0, r"V = E_{11}N", r"k e_1"), (3.0, r"E_{22}N = E_{21}V", r"k e_2")):
        c.rounded_rect(x0, 0.0, x0 + 1.8, 0.8, 0.15, color="ink", width=0.8)
        c.label((x0 + 0.9, 0.4), lab, pos="center")
        c.label((x0 + 0.9, -0.3), sub, pos="center", size="footnotesize", color="muted")
    c.arrow((1.9, 0.6), (2.9, 0.6), color="accent", label=r"E_{21}", pos="above", at=0.5)
    c.arrow((2.9, 0.2), (1.9, 0.2), label=r"E_{12}", pos="below", at=0.5)
