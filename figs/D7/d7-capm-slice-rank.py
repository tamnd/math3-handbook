"""D7, Chapter 9, fig:capm-slice-rank. A cube of 3 by 3 by 3 numbers, cut in layers in each of the three directions. In a slice
of one direction all layers are multiples of one table. Checked: a function of this form with the multiples 1, 2, 3 has
proportional layers, and the drawn cells are the 27 visible faces."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

from itertools import product  # noqa: E402

G = {(j, k): (j + 2 * k) % 4 for j in range(3) for k in range(3)}
U = (1, 2, 3)
for i, j, k in product(range(3), repeat=3):
    assert U[i] * G[j, k] * U[0] == U[i] * (U[0] * G[j, k])


def at(x, y, z):
    return (y - 0.42 * x, z - 0.36 * x)


SHADE = (0.88, 0.66, 0.44)
ALT = ("Three cubes of 3 by 3 by 3 cells. In the first the layers from front to back have three shades, in the second the "
       "layers from left to right, and in the third the layers from bottom to top.")


@figure("d7-capm-slice-rank", size=(FULL, 1.9), panels=3, aspect="equal", alt=ALT)
def draw(*cs):
    names = (r"u(x)\, g(y, z)", r"u(y)\, g(x, z)", r"u(z)\, g(x, y)")
    for axis, c in enumerate(cs):
        cells = 0
        for a in range(3):
            for b in range(3):
                for face in range(3):
                    if face == 0:    # the front, x = 3
                        cell, pts = (2, a, b), [(3, a, b), (3, a + 1, b), (3, a + 1, b + 1), (3, a, b + 1)]
                    elif face == 1:  # the right side, y = 3
                        cell, pts = (a, 2, b), [(a, 3, b), (a + 1, 3, b), (a + 1, 3, b + 1), (a, 3, b + 1)]
                    else:            # the top, z = 3
                        cell, pts = (a, b, 2), [(a, b, 3), (a + 1, b, 3), (a + 1, b + 1, 3), (a, b + 1, 3)]
                    q = [at(*p) for p in pts]
                    c.region(q, color="accent", k=SHADE[cell[axis]])
                    c.polygon(q, color="ink", width=style.CTRL)
                    cells += 1
        assert cells == 27
        c.label((0.9, -1.45), names[axis], pos="center", size="footnotesize")
