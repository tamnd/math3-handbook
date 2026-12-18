"""G2, Chapter 3, fig:isp-cube-diagonals.

The four diagonals of the cube [-1,1]^3, the diagonal through v_i of Section 3.4 marked i at its upper end, with
v_1 = (1,1,1), v_2 = (1,-1,-1), v_3 = (-1,1,-1), v_4 = (-1,-1,1). (a) The cube. (b) The cube after the quarter-turn
Q about the vertical axis: the label of each diagonal is carried along with it, and the diagonals are moved in the
4-cycle (1 2 4 3).

The method: Q is the rotation by pi/2 about e3. The program checks that Q maps the cube to itself, that it acts on the
diagonals as the 4-cycle (1 2 4 3), and that the 24 rotations of the cube act on the diagonals as the 24 distinct permutations of S_4.
"""

import itertools
import math

import numpy as np

from mhb.figlib import figure
from solidkit import faces, rotation, spin, vertices, wire

VIEW = (-78, 30)
V = vertices("cube")
F = faces(V)
VS = np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)], float)
D = np.array([v if v[2] > 0 else -v for v in VS])            # the upper ends of the diagonals
Q = rotation((0, 0, 1), math.pi / 2)
COL = ["series1", "series2", "series3", "series4"]


def which(x):
    """The number (from 0) of the diagonal through x."""
    return next(i for i, d in enumerate(D) if np.allclose(np.cross(x, d), 0))


def act(R):
    return tuple(which(R @ d) for d in D)


assert all(min(np.linalg.norm(V - Q @ v, axis=1)) < 1e-9 for v in V)
assert np.allclose(D, [(1, 1, 1), (-1, 1, 1), (1, -1, 1), (-1, -1, 1)])
assert act(Q) == (1, 3, 0, 2)                              # 1 -> 2 -> 4 -> 3 -> 1
signed = [np.array(P, float) * np.array(s)[:, None] for P in itertools.permutations(np.eye(3))
          for s in itertools.product((1, -1), repeat=3)]
group = [R for R in signed if np.linalg.det(R) > 0]
assert len(group) == 24 and len({act(R) for R in group}) == 24

ALT = ("Two panels, each a cube drawn by its edges with its four diagonals in four colours, numbered 1 to 4 at their "
       "upper ends. Left: the cube. Right: the cube after a quarter-turn about the vertical axis, shown by a curved "
       "arrow on top; each number has moved one corner along, so the diagonals are permuted as 1 to 2 to 4 to 3 to 1.")


@figure("g2-isp-cube-diagonals", size=(4.8, 2.3), panels=2, view=VIEW, share=True, alt=ALT)
def diagonals(a, b):
    for c, R in ((a, np.eye(3)), (b, Q)):
        wire(c, V, F, VIEW, color="ink", width=0.5)
        for i, d in enumerate(D):
            e = R @ d
            c.segment3(-e, e, color=COL[i], width=0.9)
            if np.allclose(e, D[2]):      # the front upper corner: edges run up and down, so the label goes below right
                c.label(e, str(i + 1), pos="below right", color=COL[i])
            else:
                c.label(1.3 * e, str(i + 1), pos="above", color=COL[i])
    b.segment3((0, 0, 1), (0, 0, 1.75), color="muted", width=0.5)
    spin(b, (0, 0, 1.6), (0, 0, 1), 0.4, math.pi / 2, start=-math.pi, label=r"\tfrac{\pi}{2}", pos="below right", gap=4)
