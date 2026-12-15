"""A2, Chapter 3, fig:dual-map-diagram. The dual map T' sends a functional psi on W to psi composed with T.

The top row is V, W and the field F, with the maps T and psi. The composite psi T goes from V to F, so it is a
functional on V: it is T'(psi). The bottom row shows T' going the other way, from W^* to V^*. The program checks on
an example, T(x, y) = (x + y, 2y, x) from R^2 to R^3 and psi(u, v, w) = u - w, that the row of psi T is the row of psi
times the matrix of T, which is the transpose of T applied to the column of psi.
"""

import numpy as np

from mhb.figlib import WIDE, figure, style

A = np.array([[1, 1], [0, 2], [1, 0]])
PSI = np.array([1, 0, -1])
assert (PSI @ A == A.T @ PSI).all() and (PSI @ A).tolist() == [0, 1]

PV, PW, PF = np.array([0.0, 0.0]), np.array([2.6, 0.0]), np.array([5.2, 0.0])
QW, QV = np.array([1.3, -1.3]), np.array([3.9, -1.3])

ALT = ("A diagram. The top row has V, W and F with an arrow T from V to W and an arrow psi from W to F. A curved "
       "arrow from V to F below the row is labelled T prime of psi equals psi after T. The bottom row has W star on "
       "the left and V star on the right, with an arrow T prime from W star to V star.")


def arrow(c, p, q, text, pos, col="ink", gap=0.42):
    d = (q - p) / np.linalg.norm(q - p)
    c.arrow(p + gap * d, q - gap * d, color=col, width=style.VECTOR)
    c.label((p + q) / 2, text, pos=pos, color=col, size="footnotesize")


@figure("a2-dual-map-diagram", size=(WIDE, 1.6), alt=ALT)
def diagram(c):
    arrow(c, PV, PW, "T", "above")
    arrow(c, PW, PF, r"\psi", "above")
    ts = np.linspace(0.0, 1.0, 60)
    arc = np.column_stack([0.35 + 4.5 * ts, -0.4 * np.sin(np.pi * ts) - 0.2])
    c.path(arc[:-1], color="series1", width=style.VECTOR)
    c.arrow(arc[-2], arc[-1], color="series1", width=style.VECTOR)
    c.label((2.6, -0.6), r"T'(\psi) = \psi \circ T", pos="below", color="series1", size="footnotesize")
    arrow(c, QW, QV, "T'", "above", col="series2", gap=0.5)
    c.label((2.6, -1.3), r"\psi \mapsto \psi \circ T", pos="below", color="series2", size="footnotesize")
    for p, s in [(PV, "V"), (PW, "W"), (PF, "F"), (QW, "W^{*}"), (QV, "V^{*}")]:
        c.label(p, s, pos="center")
