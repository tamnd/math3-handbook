"""N15, Chapter 9, fig:ochr-support. dim F(x) for the cokernel of the matrix with rows (w, z^2) and (z, w)."""

import numpy as np

from mhb.figlib import HALF, figure

T = np.linspace(-1.12, 1.12, 121)
CUSP = np.column_stack([T**2, T**3])


def dim(z, w):
    m = np.array([[w, z * z], [z, w]])
    return 2 - int(np.linalg.matrix_rank(m, tol=1e-9))


assert dim(0, 0) == 2 and dim(0.5, 0.5) == 0 and dim(-0.5, 0) == 0
assert all(dim(z, w) == 1 for z, w in CUSP if z > 0.01)

ALT = ("A curve with a sharp corner at 0 that opens to the right. The number 2 stands at the corner, the number 1 on "
       "each of the two branches, and the number 0 at the free places on both sides of the curve.")


@figure("n15-ochr-support", size=(HALF, 2.4), alt=ALT)
def draw(a):
    a.axes(-0.8, 1.5, -1.4, 1.4, xlabel="z", ylabel="w", xticks=[], yticks=[], over=0.12, zero="")
    a.curve(CUSP, color="accent", width=1.6)
    a.point((0, 0), color="accent", r=2.6)
    a.label((0, 0), "2", pos="above left", gap=4)
    a.label((0.81, 0.729), "1", pos="above left", gap=3)
    a.label((0.81, -0.729), "1", pos="below left", gap=3)
    a.label((0.95, 0.27), "0", pos="center")
    a.label((-0.45, 0.8), "0", pos="center")
    a.label((-0.45, -0.8), "0", pos="center")
