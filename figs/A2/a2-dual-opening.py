"""A2, Chapter 3, fig:dual-opening. A linear functional on the plane drawn as a stack of level lines.

phi(x, y) = x + 2y. Its level lines phi = k for the integers k are parallel lines, evenly spaced, and the line phi = 0
passes through the origin. The value phi(v) for v = (1, 1) is 3: the arrow v crosses the lines 1 and 2 and ends on the
line 3. A second vector u = (2, -1) lies along the line phi = 0, so phi(u) = 0. The program checks these values.
"""

import numpy as np

from mhb.figlib import WIDE, figure, style

PHI = np.array([1.0, 2.0])
V = np.array([1.0, 1.0])
U = np.array([2.0, -1.0])
assert PHI @ V == 3 and PHI @ U == 0
X0, X1, Y0, Y1 = -2.6, 2.6, -1.8, 2.2
KS = range(-4, 6)


def level(k):
    """The part of the line x + 2y = k inside the window."""
    xs = np.linspace(X0, X1, 400)
    ys = (k - xs) / 2
    keep = (ys >= Y0) & (ys <= Y1)
    return np.column_stack([xs[keep], ys[keep]])


ALT = ("Parallel lines of slope minus one half fill the plane. They are the level lines x + 2y = k of the functional "
       "phi for the integers k, labelled at their right ends; the line 0 passes through the origin. An arrow v from "
       "the origin to (1, 1) crosses the lines 1 and 2 and ends on the line 3. An arrow u lies along the line 0.")


@figure("a2-dual-opening", size=(WIDE, 2.6), alt=ALT)
def opening(c):
    c.axes(X0, X1, Y0, Y1, xlabel="x", ylabel="y", xticks=(), yticks=())
    for k in KS:
        pts = level(k)
        if len(pts) < 2:
            continue
        col = "series1" if k == 3 else ("ink" if k == 0 else "muted")
        c.path(pts, color=col, width=style.VECTOR if k in (0, 3) else style.CTRL)
        if -1 <= k <= 4:
            c.label(pts[-1], str(k), pos="right", color=col, size="footnotesize")
    c.arrow((0, 0), V, color="series1", width=style.CURVE, label="v", pos="right", at=0.75)
    c.arrow((0, 0), U, color="series2", width=style.CURVE, label="u", pos="below")
    c.label((X1, Y1), r"\varphi(x, y) = x + 2y", pos="below left", size="footnotesize")
