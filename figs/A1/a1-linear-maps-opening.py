"""A1, Chapter 6, fig:linear-maps-opening. A face before and after the linear map with the matrix A.

A has the columns (1.25, -0.25) and (0.5, 1). (a) The face on the square grid. (b) The image of the face, on the image
of the grid, the lattice of the two columns. The method: the program applies A to every point of the outline of the
face, so the image is computed, not drawn by eye, and it checks that A sends e1 and e2 to its columns.
"""

import numpy as np
from c3kit import plane
from c6kit import apply, face

from mhb.figlib import FULL, figure

A = [[1.25, 0.5], [-0.25, 1]]
assert apply(A, [(1, 0), (0, 1)]) == [(1.25, -0.25), (0.5, 1.0)]
WINDOW = (-1.0, 4.2, -1.0, 2.9)


ALT = ("(a) A round face with two eyes, a triangle nose and a smile, on a square grid, with arrows e1 and e2. (b) "
       "The face as a tilted oval with the same features, on a slanted grid, with arrows A e1, right and slightly "
       "down, and A e2, up and to the right.")


@figure("a1-linear-maps-opening", size=(FULL, 2.2), panels=2, alt=ALT)
def opening(a, b):
    for c, M in ((a, None), (b, A)):
        plane(c, M, r=5, window=WINDOW)
        face(c, M)
        cols = np.eye(2) if M is None else np.asarray(M, float)
        name = "" if M is None else "A"
        c.arrow((0, 0), cols[:, 0], label=rf"{name}\mathbf{{e}}_1", pos="below")
        c.arrow((0, 0), cols[:, 1], label=rf"{name}\mathbf{{e}}_2", pos="left")
        c.point((0, 0))
    a.caption = "the face"
    b.caption = "its image under $A$"
