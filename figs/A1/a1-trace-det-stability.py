"""A1, Chapter 9, fig:trace-det-stability. Stability on the plane of (trace, determinant) of 2 by 2 systems.

The stable systems x' = A x are those with tr A < 0 and det A > 0 (the tinted quarter). The parabola
d = t^2 / 4 separates real eigenvalues (below) from complex ones (above); the saddles have d < 0 and the centers
lie on t = 0, d > 0. The dots are the four matrices of fig:phase-gallery: the saddle (2, -3), the node (-4, 3), the
spiral (-2, 5) and the center (0, 4). The method: the program computes each dot from its matrix, and asserts that
the region it falls in agrees with the eigenvalues and with stability (all real parts negative).
"""

import numpy as np

from mhb.figlib import figure, style

MATS = {
    "saddle": np.array([[1.0, 1.0], [4.0, 1.0]]),
    "node": np.array([[-2.0, 1.0], [1.0, -2.0]]),
    "spiral": np.array([[-1.0, -4.0], [1.0, -1.0]]),
    "center": np.array([[0.0, 1.0], [-4.0, 0.0]]),
}
PTS = {k: (float(np.trace(M)), float(np.linalg.det(M))) for k, M in MATS.items()}
assert all(np.allclose(PTS[k], w) for k, w in
           {"saddle": (2, -3), "node": (-4, 3), "spiral": (-2, 5), "center": (0, 4)}.items())
for k, M in MATS.items():
    t, d = PTS[k]
    stable = bool(np.all(np.linalg.eigvals(M).real < 0))
    assert stable == (t < 0 and d > 0) == (k in ("node", "spiral"))
    assert (abs(np.linalg.eigvals(M).imag).max() > 0) == (d > t * t / 4)
T0, T1, D0, D1 = -5.2, 3.6, -4.2, 7.2
ALT = ("The plane of trace and determinant with an upward parabola through the origin. The upper left quarter is "
       "tinted and marked stable. Four dots mark a saddle below the horizontal axis, a node, a spiral and a center.")


@figure("a1-trace-det-stability", size=(3.9, 2.8), aspect="auto", alt=ALT)
def trace_det_stability(c):
    c.region([(T0, 0), (0, 0), (0, D1), (T0, D1)], color="accent", k=0.88)
    c.axes(T0, T1, D0, D1, xlabel=r"\operatorname{tr} A", ylabel=r"\det A", xticks=[-4, -2, 2],
           yticks=[-2, 2, 4, 6])
    c.function(lambda t: t * t / 4, -5.0, 5.0, ymax=D1, color="muted", width=style.VECTOR)
    c.segment((0, 0), (0, D1), color="ink", width=style.VECTOR)
    c.text((-1.0, 6.6), "stable", pos="center", color="accent", size="footnotesize")
    c.text((1.9, 5.8), "unstable", pos="center", size="footnotesize")
    c.text((-2.4, -2.6), "saddles", pos="center", size="footnotesize")
    c.label((3.0, 2.25), r"\det = \tfrac14\operatorname{tr}^2", pos="below right", color="muted", size="footnotesize")
    pos = {"saddle": "right", "node": "below", "spiral": "left", "center": "right"}
    for k, p in PTS.items():
        c.point(p, label=r"\text{" + k + "}", pos=pos[k], color="ink", r=1.8)
