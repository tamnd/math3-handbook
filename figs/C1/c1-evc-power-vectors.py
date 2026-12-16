"""C1, Chapter 9, fig:evc-power-vectors. The power method in the plane. A is the symmetric 2 x 2 matrix with the
eigenvalues 2 and 1 and the eigenvectors at 30 and 120 degrees. Starting from x_0 = (0, 1) at 90 degrees, the
program draws the unit iterates x_0, ..., x_6 and checks that the angle to the line of v_1 falls by the factor
tan(angle_{k+1}) / tan(angle_k) = 1/2 = lambda_2 / lambda_1 at each step."""

import math

import numpy as np

from _evc import power
from mhb.figlib import HALF, figure

T = math.radians(30)
V1 = np.array([math.cos(T), math.sin(T)])
V2 = np.array([-math.sin(T), math.cos(T)])
A = 2 * np.outer(V1, V1) + np.outer(V2, V2)
XS, _ = power(A, [0.0, 1.0], 6)
TANS = [abs(x @ V2) / abs(x @ V1) for x in XS]
for k in range(6):
    assert abs(TANS[k + 1] / TANS[k] - 0.5) < 1e-12

ALT = ("The unit circle with two dashed lines through the origin: the eigenvector line v_1 at 30 degrees and v_2 at "
       "120 degrees. Seven arrows from the origin show the unit iterates x_0 to x_6 of the power method. x_0 points "
       "straight up, at 60 degrees from v_1; each later arrow lies closer to v_1, with the tangent of the angle "
       "halved each step, and x_6 is close to v_1.")


@figure("c1-evc-power-vectors", size=(HALF, 2.0), aspect="equal", alt=ALT)
def plot(c):
    c.circle((0, 0), 1, color="light", width=0.5)
    for v, name in ((V1, "v_1"), (V2, "v_2")):
        c.segment(tuple(-1.15 * v), tuple(1.15 * v), color="muted", width=0.5, dash="dashed")
        c.label(tuple(1.15 * v), name, pos="above right" if name == "v_1" else "above left", size="footnotesize",
                color="muted", gap=2)
    for k, x in enumerate(XS):
        c.arrow((0, 0), tuple(x), color="accent" if k else "ink", width=0.8)
    for k in (0, 1, 2):
        c.label(tuple(XS[k]), f"x_{k}", pos="above" if k == 0 else "above left", size="footnotesize", gap=2)
