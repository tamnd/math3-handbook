"""S4, Chapter 1, fig:s4-mil-million-cube. A million small cubes: ten slabs of a hundred thousand, one behind the
other, make a cube of big cubes, 10 big cubes along each edge. Each big cube is 10 cm on each side, so the cube of a
million is 1 m on each side. Lan stands next to it.

Method: one cell of the drawing is one big cube of 1000 small cubes; the cube is 10 x 10 x 10 cells. The code checks
10 x 10 x 10 x 1000 = 1 000 000 and that 10 edges of 10 cm make 100 cm, which is 1 m.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_mil import box, child, tex  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402
from mhb.figlib.school import kid  # noqa: E402

B = 0.2             # one big cube, 10 cm, on the canvas
N = 10
assert N ** 3 * 1000 == 1_000_000 and N * 10 == 100
S = 1.3 * (N * B) / 1.17


@figure("s4-mil-million-cube", size=(FULL * 0.8, 2.6), alt="A cube made of big cubes, ten along each edge, a thousand big cubes in all. It holds a million small cubes and is 1 m on each side. Lan stands next to it, a little taller than the cube.")
def million_cube(c):
    kid(c)
    box(c, 0.0, 0.0, N * B, N * B, N * B, cells=(N, N, N), u=B)
    c.text((N * B / 2, -0.3), "1 m", pos="center", size="normalsize")
    c.text((N * B + 0.5 * N * B + 0.4, 0.32 * N * B / 2 + N * B / 2), "1 m", pos="center", size="normalsize")
    c.text((N * B / 2 + 0.5, N * B * 1.32 + 0.35), f"${tex(N ** 3 * 1000)}$", pos="center", size="large")
    child(c, 5.3, 0.0, "Lan", s=S)
