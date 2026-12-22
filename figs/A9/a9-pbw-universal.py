"""A9, Chapter 10, fig:pbw-universal. The triangle L, U(L), A of the universal property.

The program checks the property in one case: for sl_2 and A = M_2 the map F sends ef - fe - h to 0.
"""

import numpy as np

from mhb.figlib import FULL, figure

E, F, H = (np.array(m) for m in ([[0, 1], [0, 0]], [[0, 0], [1, 0]], [[1, 0], [0, -1]]))
assert not (E @ F - F @ E - H).any()

ALT = ("A triangle of maps. L is at the top left, U(L) at the top right, and A below U(L). A solid arrow iota goes from L "
       "to U(L), a solid arrow f goes from L to A, and a dashed arrow F goes from U(L) down to A.")


@figure("a9-pbw-universal", size=(FULL * 0.75, 1.6), alt=ALT)
def universal(c):
    c.label((0, 1.2), "L", pos="center")
    c.label((2.4, 1.2), "U(L)", pos="center")
    c.label((2.4, 0), "A", pos="center")
    c.arrow((0.18, 1.2), (2.05, 1.2), color="ink", width=0.8)
    c.label((1.1, 1.2), r"\iota", pos="above", size="footnotesize")
    c.arrow((0.17, 1.11), (2.22, 0.1), color="ink", width=0.8)
    c.label((1.12, 0.58), "f", pos="below left", size="footnotesize")
    c.arrow((2.4, 1.02), (2.4, 0.19), color="accent", width=0.9, dash="dashed")
    c.label((2.43, 0.6), "F", pos="right", size="footnotesize", color="accent")
