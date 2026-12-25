"""N2, Chapter 8, fig:inv-newton-rn-steps.

Newton's method (alg:newton-rn) for the system x^2 + y^2 = 4, xy = 1, whose solutions are the four points where the
circle meets the hyperbola. (a) The two curves and the Newton iterates from (1, 0) and from (0.2, 1.2), which reach
the solutions (2 cos 15°, 2 sin 15°) and (2 sin 15°, 2 cos 15°). (b) The error |x_k - p| on a logarithmic scale for
the start (2, 1) of the text: 4.9e-1, 7.0e-2, 1.8e-3, 1.5e-6, 1.1e-12. The number of correct digits about doubles
at each step.

The method: the program runs Newton's method with numpy's linear solver, as the Go package examples/N2/newtonrn
does with the LU factorization of A1, checks the two limits, and checks the errors of panel (b) to three digits.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

F = lambda v: np.array([v[0] ** 2 + v[1] ** 2 - 4, v[0] * v[1] - 1])
J = lambda v: np.array([[2 * v[0], 2 * v[1]], [v[1], v[0]]])
c, s = 2 * math.cos(math.pi / 12), 2 * math.sin(math.pi / 12)
P, Q = np.array([c, s]), np.array([s, c])
assert np.allclose(F(P), 0) and np.allclose(F(Q), 0)


def newton(x, n=8):
    path = [np.array(x, float)]
    for _ in range(n):
        path.append(path[-1] - np.linalg.solve(J(path[-1]), F(path[-1])))
    return path


A = newton((1, 0))
B = newton((0.2, 1.2))
assert np.linalg.norm(A[-1] - P) < 1e-14 and np.linalg.norm(B[-1] - Q) < 1e-14
E = [np.linalg.norm(x - P) for x in newton((2, 1), 5)]
for e, w in zip(E, (4.872e-1, 7.039e-2, 1.772e-3, 1.502e-6, 1.128e-12)):
    assert abs(e - w) < 0.002 * w
assert np.allclose(newton((2, 1), 2)[1], (2, 0.5))

ALT = ("Left: a part of the circle of radius 2 and one branch of the hyperbola xy = 1, meeting in two points. Two "
       "broken lines of Newton steps start at (1, 0) and at (0.2, 1.2) and end after a few steps at the two meeting "
       "points. Right: a plot of the logarithm of the error against the step number; the points fall faster and "
       "faster, from about 0.5 to about 1e-12 in four steps.")


@figure("n2-newton-rn-steps", size=(FULL, 2.6), panels=2, share=False, ratios=(1.1, 1), alt=ALT)
def newton_rn_steps(a, b):
    a.view(-0.4, 2.8, -0.4, 2.6)
    a.axes(-0.4, 2.8, -0.4, 2.6, xticks=(1, 2), yticks=(1, 2), xticklabels=("1", ""), yticklabels=("1", ""))
    a.label((2, 0), "2", pos="below right", size="footnotesize", gap=2.6)
    a.label((0, 2), "2", pos="below left", size="footnotesize", gap=2.6)
    a.arc((0, 0), 2, -10, 100, color="ink", width=0.9)
    a.function(lambda x: 1 / x, 0.38, 2.8, color="ink", width=0.9, dash="dashed")
    for path, col in ((A, "accent"), (B, "ink")):
        a.polyline(path[:5], color=col, width=0.7)
        a.points(path[:4], r=1.2, color=col)
    a.point(A[0], r"(1, 0)", pos="above left")
    a.point(B[0])
    a.label((0.45, 1.05), r"(0.2, 1.2)", pos="center")
    a.label((1.5, 1.32), "x^2 + y^2 = 4", pos="above right", size="footnotesize")
    a.label((2.6, 1 / 2.6), "xy = 1", pos="above", size="footnotesize")
    a.caption = "Newton steps"
    b.view(-0.5, 5.5, -13, 1)
    b.axes(-0.5, 5.5, -13, 1, xlabel="k", ylabel="", xticks=(1, 2, 3, 4), yticks=(-12, -9, -6, -3),
           zero="")
    b.label((0, 1.35), r"\log_{10} e_k", pos="below left", gap=5)
    pts = [(k, math.log10(e)) for k, e in enumerate(E[:5])]
    b.polyline(pts, color="accent", width=0.8)
    b.points(pts, r=1.4, color="accent")
    b.caption = "the error from $(2, 1)$"
