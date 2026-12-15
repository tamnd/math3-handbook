"""A2, Chapter 12, fig:wedge-hodge. In R^3 the Hodge star turns the parallelogram u ^ v into the normal vector u x v.

u = (1.2, 0.2, 0) and v = (0.3, 1.0, 0.4). Then u ^ v has the coefficients p12 = 1.14, p13 = 0.48, p23 = 0.08, and
*(u ^ v) = p23 e1 - p13 e2 + p12 e3 = (0.08, -0.48, 1.14) = u x v. The program checks this, that the vector is
orthogonal to u and v, and that its length is the area of the parallelogram (the square root of the Gram determinant).
"""

import numpy as np

from mhb.figlib import HALF, figure

U = np.array([1.2, 0.2, 0.0])
V = np.array([0.3, 1.0, 0.4])
P12, P13, P23 = U[0] * V[1] - U[1] * V[0], U[0] * V[2] - U[2] * V[0], U[1] * V[2] - U[2] * V[1]
STAR = np.array([P23, -P13, P12])
assert np.allclose(STAR, np.cross(U, V)) and np.allclose(STAR, [0.08, -0.48, 1.14])
assert abs(STAR @ U) < 1e-12 and abs(STAR @ V) < 1e-12
G = np.array([[U @ U, U @ V], [V @ U, V @ V]])
assert abs(np.linalg.norm(STAR) - np.sqrt(np.linalg.det(G))) < 1e-12

ALT = ("A shaded parallelogram in space on two arrows u and v from the origin. From the origin a third arrow, "
       "marked star of u wedge v, stands at right angles to the parallelogram; its length equals the area of the "
       "parallelogram.")


@figure("a2-wedge-hodge", size=(HALF, 2.3), view=(-50, 20), alt=ALT)
def hodge(c):
    c.polygon3([np.zeros(3), U, U + V, V], fill="accent", k=0.75, opacity=0.75, edge="ink")
    c.arrow3((0, 0, 0), U, label="u", pos="below")
    c.arrow3((0, 0, 0), V, label="v", pos="right")
    c.arrow3((0, 0, 0), STAR, color="accent", label=r"\star(u \wedge v) = u \times v", pos="above")
