"""A9, Chapter 5, fig:ssla-dual-bases. The basis e, h, f of sl_2 and its dual basis under tr(xy) on C^2.

The program checks the nine traces of the products of a basis vector and a dual vector.
"""

import numpy as np

from mhb.figlib import FULL, figure, tint

E, H, F = (np.array(m, dtype=float) for m in ([[0, 1], [0, 0]], [[1, 0], [0, -1]], [[0, 0], [1, 0]]))
BASIS = [("e", E), ("h", H), ("f", F)]
DUAL = [("f", F), (r"\tfrac12h", H / 2), ("e", E)]
assert all(np.trace(x @ y) == (i == j) for i, (_, x) in enumerate(BASIS) for j, (_, y) in enumerate(DUAL))

ALT = ("Two columns of three boxes. The left column holds e, h and f. The right column holds f, one half h, and e. A "
       "line with the label tr = 1 joins e to f, h to one half h, and f to e.")


@figure("a9-ssla-dual-bases", size=(FULL, 1.85), alt=ALT)
def dual_bases(c):
    c.label((0.45, 0.1), r"\text{basis}", pos="above", size="footnotesize")
    c.label((3.05, 0.1), r"\text{dual basis}", pos="above", size="footnotesize")
    for i, ((a, _), (b, _)) in enumerate(zip(BASIS, DUAL)):
        y = -0.2 - 0.5 * i
        c.rounded_rect(0.15, y - 0.17, 0.75, y + 0.17, 0.05, fill=tint("accent", 0.8), color="accent", width=0.7)
        c.label((0.45, y), a, pos="center", size="footnotesize")
        c.rounded_rect(2.75, y - 0.17, 3.35, y + 0.17, 0.05, color="ink", width=0.7)
        c.label((3.05, y), b, pos="center", size="footnotesize")
        c.segment((0.75, y), (2.75, y), color="muted", width=0.7)
        c.label((1.75, y), [r"\operatorname{tr}(ef) = 1", r"\operatorname{tr}(h \cdot \tfrac12h) = 1",
                            r"\operatorname{tr}(fe) = 1"][i], pos="above", size="footnotesize")
