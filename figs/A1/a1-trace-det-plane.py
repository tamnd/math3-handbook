"""A1, Chapter 8, fig:trace-det-plane. The plane of (trace, determinant) for 2 by 2 matrices.

The parabola d = t^2 / 4 splits the plane: above it the discriminant t^2 - 4 d of the characteristic polynomial is
negative (complex eigenvalues, the region tinted), below it positive (two real eigenvalues), on it zero. The points
are A = [[4, 1], [2, 3]] at (7, 10), the projection P at (1, 0), the reflection R at (0, -1), the shear S at (2, 1)
and the rotation Q at (0, 1). The method: the program computes each point from its matrix and asserts on which side
of the parabola it lies.
"""

import numpy as np

from mhb.figlib import figure, style

MATS = {
    "A": np.array([[4.0, 1.0], [2.0, 3.0]]),
    "P": np.array([[4.0, 2.0], [2.0, 1.0]]) / 5,
    "R": np.array([[3.0, 4.0], [4.0, -3.0]]) / 5,
    "S": np.array([[1.0, 1.0], [0.0, 1.0]]),
    "Q": np.array([[0.0, -1.0], [1.0, 0.0]]),
}
PTS = {k: (float(np.trace(M)), float(np.linalg.det(M))) for k, M in MATS.items()}
WANT = {"A": (7, 10), "P": (1, 0), "R": (0, -1), "S": (2, 1), "Q": (0, 1)}
assert all(np.allclose(PTS[k], WANT[k]) for k in WANT)
SIDE = {k: np.sign(round(t * t - 4 * d, 9)) for k, (t, d) in PTS.items()}
assert SIDE == {"A": 1, "P": 1, "R": 1, "S": 0, "Q": -1}
T0, T1, D0, D1 = -3.5, 7.6, -2.0, 12.5
TOP = 2 * D1 ** 0.5
ALT = ("A parabola opening upward through the origin in the plane of trace and determinant. The inside of the "
       "parabola is tinted and marked complex; below it is marked real. Five matrices are marked as points.")
POS = {"A": "right", "P": "below right", "R": "right", "S": "below right", "Q": "left"}


@figure("a1-trace-det-plane", size=(3.9, 2.8), aspect="auto", alt=ALT)
def trace_det(c):
    ts = np.linspace(-TOP, TOP, 121)
    c.region([(t, t * t / 4) for t in ts if T0 - 1e-9 <= t] + [(TOP, D1), (T0, D1)], color="accent", k=0.88)
    c.axes(T0, T1, D0, D1, xlabel=r"t = \operatorname{tr}", ylabel=r"d = \det", xticks=[-2, 2, 4, 6],
           yticks=[4, 8])
    c.function(lambda t: t * t / 4, T0, TOP, n=160, color="accent", width=style.CURVE)
    c.text((1.0, 9.5), "complex", pos="center", color="accent", size="footnotesize")
    c.text((5.0, 2.6), "real", pos="center", size="footnotesize")
    c.label((6.3, 7.0), r"d = t^2/4", pos="right", color="accent", size="footnotesize")
    for k, p in PTS.items():
        c.point(p, label=k, pos=POS[k], color="ink", r=1.6)
