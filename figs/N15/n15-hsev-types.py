"""N15, Chapter 1, fig:hsev-types. The types (p, q) on the space of two complex variables.

The number of basis forms is C(2, p) C(2, q). The program checks that the numbers with p + q = k add to C(4, k).
"""

from math import comb

import numpy as np

from mhb.figlib import WIDE, figure, tint

N = 2
COUNT = {(p, q): comb(N, p) * comb(N, q) for p in range(3) for q in range(3)}
assert np.allclose([sum(m for (p, q), m in COUNT.items() if p + q == k) for k in range(5)],
                   [comb(2 * N, k) for k in range(5)])

ALT = ("A square of nine boxes. The box in column p and row q, both from 0 to 2, has the type (p, q) and below it the "
       "number of basis forms: 1, 2, 1 in the lowest row, 2, 4, 2 in the middle row and 1, 2, 1 in the upper row. "
       "Arrows to the right have the label del, arrows up have the label del bar.")


@figure("n15-hsev-types", size=(WIDE * 0.8, 2.9), alt=ALT)
def types(c):
    dx, dy, w, h = 1.9, 1.5, 0.52, 0.36
    for (p, q), m in COUNT.items():
        x, y = p * dx, q * dy
        c.rounded_rect(x - w, y - h, x + w, y + h, 0.1, color="ink", width=0.7, fill=tint("accent", 0.88))
        c.label((x, y + 0.13), f"({p}, {q})", pos="center", size="small")
        c.label((x, y - 0.17), str(m), pos="center", size="footnotesize", color="accent")
        if p < N:
            c.arrow((x + w + 0.06, y), (x + dx - w - 0.06, y))
            c.label((x + dx / 2, y), r"\partial", pos="above", size="small", gap=3)
        if q < N:
            c.arrow((x, y + h + 0.06), (x, y + dy - h - 0.06))
            c.label((x, y + dy / 2), r"\bar\partial", pos="right", size="small", gap=3)
    c.view(-0.7, 2 * dx + 0.7, -0.5, 2 * dy + 0.5)
