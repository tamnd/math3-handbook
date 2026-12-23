"""P8, Chapter 6, fig:rmn-angle. The first eigenvector of a perturbed matrix, and the bound for the angle.

S is diagonal with the entries 2 and 1, and E has zeros on the diagonal and r beside it, so |E| = r and the gap is 1.
The angle alpha between the first eigenvectors of S and S + E has tan(2 alpha) = 2r. The program checks this formula,
the angle of 15.5 degrees for r = 0.3, and the bound sin(alpha) <= 2r.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def angle(r):
    w, v = np.linalg.eigh(np.array([[2, r], [r, 1]]))
    return math.acos(min(1.0, abs(v[0, 1])))


for r in (0.05, 0.3, 0.5):
    assert math.isclose(angle(r), math.atan(2 * r) / 2, abs_tol=1e-7)
    assert math.sin(angle(r)) <= 2 * r
ALPHA = angle(0.3)
assert math.isclose(math.degrees(ALPHA), 15.5, abs_tol=0.05)

ALT = ("(a) Two unit vectors from the origin: x along the horizontal axis and y turned up by 15.5 degrees, with a part "
       "of the unit circle. (b) The solid curve of the sine rises from 0 to 0.38 at r = 0.5, below the dashed line 2r.")


@figure("p8-rmn-angle", size=(0.85 * FULL, 1.7), panels=2, share=False, aspect="auto", alt=ALT)
def angles(a, b):
    a.axes(0, 1.15, -0.1, 0.62, xlabel="", ylabel="", xticks=[], yticks=[], over=0.05)
    a.curve([(math.cos(t), math.sin(t)) for t in np.linspace(-0.08, 0.6, 41)], color="light", width=0.8)
    y = (math.cos(ALPHA), math.sin(ALPHA))
    a.vector((0, 0), (1, 0), color="accent")
    a.vector((0, 0), y, color="series1")
    a.angle((0, 0), (1, 0), y, r"\alpha", r=34)
    a.label((1, 0), "x", pos="below left")
    a.label(y, "y", pos="above left")
    a.caption = "two eigenvectors"
    b.axes(0, 0.52, 0, 1.0, xlabel="r", ylabel="", xticks=[0.25, 0.5], yticks=[0.5, 1], over=0.02)
    b.curve([(float(r), math.sin(angle(r))) for r in np.linspace(0, 0.5, 51)], color="accent", width=1.2)
    b.segment((0, 0), (0.5, 1), color="ink", width=0.9, dash="dashed")
    b.caption = r"$\sin \alpha$ and the bound"
