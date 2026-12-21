"""G2, Chapter 1, fig:hax-crossbar. The crossbar theorem.

D lies inside the angle BAC: on the side of AB that holds C and on the side of AC that holds B. The ray from A
through D meets the segment BC at F. The program checks the two sides and finds F with 0 < t < 1 on BC and s > 0 on
the ray.
"""

import numpy as np

from mhb.figlib import figure

A, B, C = np.array([0.0, 0.0]), np.array([3.2, 0.3]), np.array([1.0, 1.9])
D = np.array([1.1, 0.75])


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


assert cross(B - A, D - A) * cross(B - A, C - A) > 0      # D and C on one side of AB
assert cross(C - A, D - A) * cross(C - A, B - A) > 0      # D and B on one side of AC
s, t = np.linalg.solve(np.column_stack([D - A, -(C - B)]), B - A)
F = B + t * (C - B)
assert 0 < t < 1 and s > 1
R = A + 1.35 * s * (D - A)

ALT = ("An angle with vertex A and arms through B and C, with its inside lightly shaded. A point D inside the angle. "
       "The ray from A through D goes on and crosses the segment BC at a point F.")


@figure("g2-hax-crossbar", size=(3.0, 2.0), alt=ALT)
def crossbar(c):
    c.region([A, A + 1.25 * (B - A), A + 1.25 * (C - A)], color="accent")
    c.segment(A, A + 1.25 * (B - A), width=1.0)
    c.segment(A, A + 1.25 * (C - A), width=1.0)
    c.segment(B, C, color="ink", width=1.4)
    c.segment(A, R, color="accent", width=1.0)
    c.point(A, "A", pos="left")
    c.point(B, "B", pos="below")
    c.point(C, "C", pos="left")
    c.point(D, "D", pos="above left")
    # F goes a little below the line AF and further out, where the two lines through F are further apart.
    c.point(F, color="accent")
    c.label(F, "F", pos=-5, gap=5.0, color="accent", halo=True)
