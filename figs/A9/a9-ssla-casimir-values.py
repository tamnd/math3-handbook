"""A9, Chapter 5, fig:ssla-casimir-values. The Casimir element of sl_2 on V(m) for two invariant forms.

The program builds V(m), computes ef + fe + h^2/2 as a matrix, and checks that it is the number m(m + 2)/2. For the
Killing form, which is 4 tr(xy), it divides by 4.
"""

from fractions import Fraction

import numpy as np

from mhb.figlib import FULL, figure

MS = range(7)


def casimir(m):
    """Twice the matrix of ef + fe + h^2/2 on V(m), as a number."""
    n = m + 1
    h = np.diag([m - 2 * i for i in range(n)])
    e, f = np.zeros((n, n), dtype=int), np.zeros((n, n), dtype=int)
    for i in range(m):
        e[i, i + 1], f[i + 1, i] = m - i, i + 1
    c = 2 * (e @ f + f @ e) + h @ h
    assert (c == c[0, 0] * np.eye(n, dtype=int)).all()
    return Fraction(int(c[0, 0]), 2)


TRACE = [casimir(m) for m in MS]
KILL = [v / 4 for v in TRACE]
assert TRACE == [Fraction(m * (m + 2), 2) for m in MS]
assert TRACE[2] == 4 and KILL[2] == 1

ALT = ("Points over m = 0 to 6. The upper points, for the trace form of C^2, have the values 0, 3/2, 4, 15/2, 12, 35/2, 24. "
       "The lower points, for the Killing form, have the values 0, 3/8, 1, 15/8, 3, 35/8, 6.")
SX, SY = 0.62, 0.1


@figure("a9-ssla-casimir-values", size=(FULL, 3.0), alt=ALT)
def casimir_values(c):
    c.arrow((0, 0), (6.5 * SX, 0), color="muted", width=0.5)
    c.label((6.5 * SX, 0), "m", pos="right", size="footnotesize")
    for m in MS:
        c.segment((m * SX, -0.03), (m * SX, 0.03), color="muted", width=0.5)
        c.label((m * SX, -0.05), str(m), pos="below", size="footnotesize")
    for vals, color, pos, name in ((TRACE, "accent", "above left", r"\tfrac12m(m + 2)"),
                                   (KILL, "ink", "above", r"\tfrac18m(m + 2)")):
        pts = [(m * SX, float(v) * SY) for m, v in zip(MS, vals)]
        for m, (p, v) in enumerate(zip(pts, vals)):
            c.point(p, color=color)
            if m:
                c.label(p, str(v), pos="above right" if m == 1 and color == "ink" else pos, color=color, size="footnotesize", gap=4)
        c.label((pts[-1][0] + 0.12, pts[-1][1]), name, pos="right", color=color, size="footnotesize")
