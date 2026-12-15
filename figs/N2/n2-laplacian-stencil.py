"""N2, Chapter 6, fig:hder-laplacian-stencil.

The five point stencil on a square grid of step h: the centre a with the weight -4 and its four neighbours
a +- h e_1, a +- h e_2 with the weight 1.

The method: the program applies the weights to u = e^x cos y at a = 0 with h = 0.1 and h = 0.05, and checks that the
quotient is 0.0016667 and 0.00041667, close to h^2/6, as in the chapter.
"""

import math

from mhb.figlib import figure

u = lambda x, y: math.exp(x) * math.cos(y)
WEIGHTS = {(0, 0): -4, (1, 0): 1, (-1, 0): 1, (0, 1): 1, (0, -1): 1}


def stencil(h):
    return sum(w * u(i * h, j * h) for (i, j), w in WEIGHTS.items()) / h ** 2


assert abs(stencil(0.1) - 0.0016667) < 1e-7
assert abs(stencil(0.05) - 0.00041667) < 1e-8
assert abs(stencil(0.05) / 0.05 ** 2 - 1 / 6) < 1e-3

ALT = ("A square grid of light lines. At the centre a dot carries the weight -4. The four grid points next to it, "
       "left, right, above and below, carry the weight 1 and are joined to the centre by short segments, so that "
       "the five points form a plus sign. A brace marks the distance h between the centre and its right neighbour.")


@figure("n2-laplacian-stencil", size=(2.4, 2.4), alt=ALT)
def laplacian_stencil(c):
    c.view(-2.4, 2.4, -2.4, 2.4)
    c.grid(-2, 2, -2, 2, step=1.0)
    for (i, j), w in WEIGHTS.items():
        if (i, j) != (0, 0):
            c.segment((0, 0), (i, j), color="accent", width=1.0)
    for (i, j), w in WEIGHTS.items():
        c.point((i, j), color="accent" if w < 0 else "ink", r=2.2)
        c.label((i, j), str(w), pos="above right", size="footnotesize")
    c.label((0, 0), r"\mathbf{a}", pos="below left")
    c.brace((1, -0.25), (0, -0.25), "h", size="footnotesize")
