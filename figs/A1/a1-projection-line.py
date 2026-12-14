"""A1, Chapter 10, fig:projection-line. The projection of b on the line through a, and the error at a right angle.

The method: a = (2, 1) and b = (1, 3). The program computes x = a.b / a.a = 1, p = x a = (2, 1) and e = b - p =
(-1, 2), checks a . e = 0, and checks the matrix P = a a^T / a^T a = (1/5)[[4, 2], [2, 1]] against P b = p. The
line is drawn past both ends so that the right angle at p is clear.
"""

import numpy as np
from c10kit import right_angle2

from mhb.figlib import WIDE, figure

A = np.array([2.0, 1.0])
B = np.array([1.0, 3.0])
X = (A @ B) / (A @ A)
P = X * A
E = B - P
assert abs(X - 1) < 1e-12 and np.allclose(P, (2, 1)) and np.allclose(E, (-1, 2))
assert abs(A @ E) < 1e-12
PM = np.outer(A, A) / (A @ A)
assert np.allclose(PM * 5, [[4, 2], [2, 1]]) and np.allclose(PM @ B, P) and np.allclose(PM @ PM, PM)
O = np.zeros(2)
ALT = ("A line through the origin along the vector a = (2, 1), and an arrow b = (1, 3) off the line. A dashed error "
       "e drops from the tip of b to the point p on the line, meeting the line at a right angle; here p happens to "
       "equal a.")


@figure("a1-projection-line", size=(WIDE, 2.3), alt=ALT)
def projection_line(c):
    c.axes(-0.6, 3.2, -0.5, 3.3, xlabel="", ylabel="", xticks=(), yticks=(), zero="")
    c.segment(-0.4 * A, 1.65 * A, color="muted", width=0.4)
    c.label(1.65 * A, r"\text{line through } \mathbf{a}", pos="right", color="muted", size="footnotesize")
    c.arrow(O, B, label=r"\mathbf{b} = (1, 3)", pos="above")
    c.arrow(O, P, color="accent", width=1.2, label=r"\mathbf{p} = \mathbf{a} = (2, 1)", pos="below right")
    c.arrow(P, B, color="accent", dash="densely dashed", label=r"\mathbf{e} = (-1, 2)", at=0.5, pos="right")
    right_angle2(c, P, E, -A, s=0.2)
    c.point(O, "0", pos="below left")
