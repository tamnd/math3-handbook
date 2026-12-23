"""P8, Chapter 9, fig:vcu-symmetrization. Two samples of eight points and the exchange of pairs by signs.

Each column is a pair. The first point of a pair has a full dot and the second one an open dot. In panel (b) the pairs
with the sign -1 are exchanged. The program checks that the signs contain both values and that the exchange keeps the
set of all points.
"""

import numpy as np

from mhb.figlib import FULL, figure

rng = np.random.default_rng(4)
X, Y = rng.uniform(0, 1, 8), rng.uniform(0, 1, 8)
E = [1, -1, -1, 1, -1, 1, 1, -1]
assert E.count(1) == 4 and E.count(-1) == 4
U = [x if e == 1 else y for x, y, e in zip(X, Y, E)]
V = [y if e == 1 else x for x, y, e in zip(X, Y, E)]
assert np.allclose(sorted([*X, *Y]), sorted([*U, *V]))
assert np.isclose(sum(e * (x - y) for e, x, y in zip(E, X, Y)), sum(U) - sum(V))

ALT = ("Two panels with eight columns. In (a) the upper row has full dots and the lower row open dots. In (b) the "
       "columns 2, 3, 5 and 8 have a minus sign, and there the open dot is in the upper row and the full dot below.")


@figure("p8-vcu-symmetrization", size=(0.9 * FULL, 1.55), panels=2, alt=ALT)
def symmetrization(a, b):
    for c in (a, b):
        for y0 in (0.0, 1.5):
            c.segment((0.3, y0), (8.7, y0), color="light", width=0.5)
        for i, e in enumerate(E):
            swap = c is b and e < 0
            up, down = (Y[i], X[i]) if swap else (X[i], Y[i])
            hi, lo = (i + 1, 1.5 + 0.9 * float(up)), (i + 1, 0.9 * float(down))
            c.segment(lo, hi, color="accent" if swap else "light", width=0.6)
            c.point(hi, color="ink", r=1.9, hollow=swap)
            c.point(lo, color="ink", r=1.9, hollow=not swap)
            if c is b:
                c.label((i + 1, 0), "+" if e > 0 else "-", pos="below", size="footnotesize", gap=4)
    a.caption = "the two samples"
    b.caption = r"after the exchange, with the signs $\varepsilon_i$"
