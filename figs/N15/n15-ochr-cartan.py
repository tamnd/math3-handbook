"""N15, Chapter 9, fig:ochr-cartan. The curve (t^2, t^3, t^5) and the slice dimensions of the two ideals."""

import numpy as np

from mhb.figlib import FULL, figure

T = np.linspace(-1.05, 1.05, 121)
CURVE = np.column_stack([T**2, T**3, T**5])
z1, z2, z3 = CURVE.T
for g in (z2**2 - z1**3, z3**2 - z1**5, 4 * z1**3 * z3 - 4 * z1**4 * z2, z3 - z1 * z2):
    assert np.allclose(g, 0)


def slice_dim(small, c):
    """Sum of the local dimensions over z1 = c: two simple points off 0; monomial ideals at 0."""
    if c != 0:
        return 2
    basis = [(i, j) for i in range(2) for j in range(2 if small else 1)]  # z2^2 = 0 and z3^2 = 0 or z3 = 0
    return len(basis)


assert (slice_dim(True, 0), slice_dim(False, 0), slice_dim(True, 1)) == (4, 2, 2)

ALT = ("Two panels. On the left, a curve with a corner at 0 that opens to the right, and a dashed vertical line through "
       "the corner. On the right, a graph over the c-axis: the horizontal line at height 2, with one point on it over "
       "0, and a second point at height 4 over 0.")


@figure("n15-ochr-cartan", size=(FULL, 2.3), panels=2, share=False, ratios=(1.0, 1.4), alt=ALT)
def draw(a, b):
    a.axes(-0.5, 1.2, -1.2, 1.2, xlabel="z_1", ylabel="z_2", xticks=[], yticks=[], over=0.15, zero="")
    a.segment((0, -1.2), (0, 1.2), color="ink", width=1.3, dash="dashed")
    a.curve(CURVE[:, :2], color="accent", width=1.6)
    a.label((0, -0.85), r"\delta = 0", pos="left", size="footnotesize", gap=4)
    a.label((0.8, 0.72), "A", pos="above left", gap=3)
    b.axes(-1.5, 1.5, 0, 4.8, xlabel="c", ylabel="", xticks=[], yticks=[], over=0.15, zero="")
    b.segment((-1.5, 2), (1.5, 2), color="accent", width=1.5)
    b.point((0, slice_dim(False, 0)), color="accent", r=2.6)
    b.point((0, slice_dim(True, 0)), color="ink", r=2.6)
    b.label((0, 2), "2", pos="below left", size="footnotesize", gap=4)
    b.label((0, 4), "4", pos="left", size="footnotesize", gap=5)
    b.label((0, 2), r"\mathcal{I}_A", pos="below right", gap=4)
    b.label((0, 4), r"\mathcal{F}", pos="right", gap=5)
    a.caption = "the curve and the line"
    b.caption = "the sums over the slices"
