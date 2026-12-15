"""S12, Chapter 7, fig:sqr-cubes. Cubes with the edges 1, 2, 3 and 4, built of unit cubes, with the volume under
each: 1, 8, 27 and 64.

Method: the cubes are drawn in an oblique view (cube of the kit). The code counts the unit cubes of a cube of edge n
as n layers of n rows of n cubes and checks that the count is n^3.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s12kit_sqr import DEPTH, cube  # noqa: E402

from mhb.figlib import WIDE, figure  # noqa: E402

EDGES = [1, 2, 3, 4]
GAP = 1.1
xs = []
x = 0.0
for n in EDGES:
    xs.append(x)
    x += n + DEPTH[0] * n + GAP
count = [sum(1 for _ in range(n) for _ in range(n) for _ in range(n)) for n in EDGES]
assert count == [n ** 3 for n in EDGES] == [1, 8, 27, 64]


@figure("s12-sqr-cubes", size=(WIDE, 2.2), alt="Four cubes in a row, built of unit cubes, with the edges 1, 2, 3 and 4. Under them are the volumes 1, 8, 27 and 64.")
def cubes(c):
    for x0, n, k in zip(xs, EDGES, count):
        cube(c, x0, 0, n)
        c.label((x0 + n / 2, 0), f"{n}^3 = {k}", pos="below")
