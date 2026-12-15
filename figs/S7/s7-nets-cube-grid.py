"""S7, Chapter 11, fig:nets-cube-grid. A cube with edges of 3 cm, with each face cut into 9 squares of 1 cm by
1 cm by a grid. The front, the top and the right are in view.

Method: box() and solid() of s7_nets draw the cube and unit_grid() draws the grid on the three faces in view. The
asserts check the count of ex:nets-cube-squares: 6 faces of 3 x 3 = 9 squares make 54 squares, and outside() counts the
same 54 squares on a stack of 27 unit cubes.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s7_nets import LIGHT, MID, SHADE, box, kid, outside, proj, solid, unit_grid  # noqa: E402

from mhb.figlib import HALF, figure  # noqa: E402

A = 3
V, F = box(A, A, A)
assert 6 * A * A == 54 == outside({(x, y, z) for x in range(A) for y in range(A) for z in range(A)})


@figure("s7-nets-cube-grid", size=(HALF, 1.6), alt="A cube with edges of 3 cm. Each face that you can see is cut into 9 small squares by a grid.")
def nets_cube_grid(c):
    kid(c)
    solid(c, V, F, fills=[SHADE, SHADE, MID, MID, LIGHT, LIGHT])
    unit_grid(c, A, A, A)
    c.text(proj((A / 2, 0, 0)), "3 cm", pos="below", size="small")
