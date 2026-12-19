"""N2, Chapter 1, fig:rn-distance-point-plane.

The line H: 3x + 4y = 12 with the normal vector a = (3, 4), the point q = (4, 3), and the foot f = (2.56, 1.08) of
the perpendicular from q. The distance is |a . q - 12| / |a| = 12 / 5 = 2.4, and each other point x of H is farther.

The method: the program computes f = q - ((a . q - 12) / a . a) a, checks that f is on H, that |q - f| = 2.4, and
that the point x = (0.8, 2.4) of H is farther from q.
"""

import numpy as np

from mhb.figlib import figure

A = np.array([3.0, 4.0])
B = 12.0
Q = np.array([4.0, 3.0])
F = Q - (A @ Q - B) / (A @ A) * A
assert np.allclose(F, (2.56, 1.08)) and abs(A @ F - B) < 1e-12
assert abs(np.linalg.norm(Q - F) - 2.4) < 1e-12 and abs(abs(A @ Q - B) / np.linalg.norm(A) - 2.4) < 1e-12
X = np.array([0.8, 2.4])
assert A @ X == B and np.linalg.norm(Q - X) > 2.4
END0, END1 = np.array([-0.6, 3.45]), np.array([4.6, -0.45])
assert abs(A @ END0 - B) < 1e-12 and abs(A @ END1 - B) < 1e-12
ALT = ("Axes x and y. A line H falls from the upper left to the lower right through (0, 3) and (4, 0). Above it "
       "lies the point q = (4, 3). A segment drops from q to the line at a right angle and meets it at the foot f; "
       "it has the length 2.4. A dashed segment joins q to another point x of the line and is longer. A short arrow "
       "in the direction of a = (3, 4) stands on the line at x.")


@figure("n2-distance-point-plane", size=(3.2, 2.4), alt=ALT)
def distance(c):
    c.axes(-0.6, 5.0, -0.6, 4.0, xticks=[1, 2, 3, 4], yticks=[1, 2, 3], xticklabels=["1", "2", "3", ""],
           yticklabels=["1", "2", ""])
    c.label((4, 0), "4", pos="below left", size="footnotesize", gap=2.6)
    c.label((0, 3), "3", pos="below left", size="footnotesize", gap=2.6)
    c.segment(END0, END1, width=1.2)
    c.label(END1, "H", pos="right")
    c.segment(F, Q, color="accent", width=1.2)
    c.label((F + Q) / 2, "2.4", pos="below right", color="accent")
    c.right_angle(F, Q, END1)
    c.segment(X, Q, color="muted", width=0.6, dash="dashed")
    c.arrow(X, X + 0.25 * A, color="ink", width=0.8, label=r"\mathbf{a}", pos="left")
    c.point(Q, r"\mathbf{q}", pos="above right", color="accent")
    c.point(F, r"\mathbf{f}", pos="below left")
    c.point(X, r"\mathbf{x}", pos="below left")
