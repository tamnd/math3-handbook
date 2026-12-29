"""C17, Chapter 9, fig:cdfr-gap. The dual side of the opening program, before and after one step of reduction.

M(y) has the rows (0, y_1, 0), (y_1, y_2, 0), (0, 0, y_1 + 1). The program checks on a grid that M(y) is positive
semidefinite exactly on the ray y_1 = 0, y_2 >= 0, so the dual value sup(-y_1) is d = 0. The face F of the opening
has F* = the matrices whose block in the rows and columns 1 and 3 is positive semidefinite. That block of M(y) is
diag(0, y_1 + 1), so after one step the dual feasible set is the half plane y_1 >= -1, and sup(-y_1) = 1 = p.
"""

import numpy as np

from mhb.figlib import figure


def m(y1, y2):
    return np.array([[0, y1, 0], [y1, y2, 0], [0, 0, y1 + 1]], float)


def psd(a):
    return np.linalg.eigvalsh(a).min() >= -1e-12


GRID = [(u, v) for u in np.linspace(-2, 1, 31) for v in np.linspace(-1, 2, 31)]
for u, v in GRID:
    assert psd(m(u, v)) == (abs(u) < 1e-12 and v >= -1e-12)
    blk = m(u, v)[np.ix_([0, 2], [0, 2])]
    assert psd(blk) == (u >= -1 - 1e-12)
D = max(-u for u, v in GRID if psd(m(u, v)))
DF = max(-u for u, v in GRID if psd(m(u, v)[np.ix_([0, 2], [0, 2])]))
assert abs(D) < 1e-12 and abs(DF - 1) < 1e-12

ALT = ("The plane of the dual variables y_1 (across) and y_2 (up). The half plane to the right of the vertical line "
       "y_1 = -1 is shaded. A thick ray goes up from the origin along the y_2 axis: it is the feasible set of the "
       "dual program, where -y_1 = 0. The line y_1 = -1 is drawn dashed and marked -y_1 = 1. An arrow points to the "
       "left, the direction in which -y_1 grows.")


@figure("c17-cdfr-gap", size=(3.3, 2.3), alt=ALT)
def gap(a):
    a.view(-2.1, 1.6, -0.9, 2.6)
    a.region([(-1, -0.9), (1.6, -0.9), (1.6, 2.6), (-1, 2.6)], color="accent")
    a.axes(-1.8, 1.2, -0.6, 1.9, xlabel="y_1", ylabel="y_2", xticks=(1,), yticks=(1,), over=0.25)
    a.segment((-1, -0.9), (-1, 2.6), color="ink", width=0.8, dash="dashed")
    a.segment((0, 0), (0, 1.9), color="accent", width=1.6)
    a.point((0, 0), color="accent")
    a.label((-1, 0), "-1", pos="below left", gap=3, size="small")
    a.label((0, 1.45), "d = 0", pos="right", gap=4)
    a.label((-1, 1.45), "-y_1 = 1 = p", pos="left", gap=4, halo=True)
    a.arrow((-0.25, -0.45), (-0.95, -0.45), color="ink", width=0.6)
    a.label((-0.6, -0.45), "-y_1", pos="below", gap=3)
    a.label((0.85, 0.6), r"y_1 \ge -1", pos="center")
