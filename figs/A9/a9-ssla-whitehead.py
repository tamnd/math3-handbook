"""A9, Chapter 5, fig:ssla-whitehead. A derivation from sl_2 to V(1) = C^2 that is x -> x v for v = v_1.

The program checks the derivation rule on the three brackets of the basis.
"""

import numpy as np

from mhb.figlib import FULL, figure, tint

E, H, F = (np.array(m) for m in ([[0, 1], [0, 0]], [[1, 0], [0, -1]], [[0, 0], [1, 0]]))
V0, V1 = np.array([1, 0]), np.array([0, 1])
D = {"e": E @ V1, "h": H @ V1, "f": F @ V1}
assert (D["e"] == V0).all() and (D["h"] == -V1).all() and not D["f"].any()
assert (E @ D["f"] - F @ D["e"] == D["h"]).all()          # [e, f] = h
assert (H @ D["e"] - E @ D["h"] == 2 * D["e"]).all()      # [h, e] = 2e
assert (H @ D["f"] - F @ D["h"] == -2 * D["f"]).all()     # [h, f] = -2f

ALT = ("On the left a box named sl_2 holds e, h and f. Three arrows named delta lead to a box named V(1) with the vectors "
       "v_0, -v_1 and 0. To the right stands delta(x) = x v_1.")


@figure("a9-ssla-whitehead", size=(FULL, 1.8), alt=ALT)
def whitehead(c):
    c.rounded_rect(0, -1.35, 0.75, 0, 0.07, fill=tint("accent", 0.85), color="accent", width=0.7)
    c.rounded_rect(1.95, -1.35, 2.85, 0, 0.07, color="ink", width=0.7)
    c.label((0.375, 0.05), r"\mathfrak{sl}_2", pos="above", size="footnotesize")
    c.label((2.4, 0.05), "V(1)", pos="above", size="footnotesize")
    for i, (a, b) in enumerate((("e", "v_0"), ("h", "-v_1"), ("f", "0"))):
        y = -0.25 - 0.43 * i
        c.label((0.375, y), a, pos="center", size="footnotesize")
        c.label((2.4, y), b, pos="center", size="footnotesize")
        c.arrow((0.6, y), (2.12, y), color="ink", width=0.8)
        c.label((1.35, y), r"\delta", pos="above", size="footnotesize")
    c.label((3.15, -0.68), r"\delta(x) = xv_1", pos="right", size="footnotesize")
