"""N7, Chapter 10, fig:cst-steps. The four steps of the proof of the spectral theorem for a symmetric 3 x 3 matrix.

A has the rows (2, 1, 0), (1, 2, 1) and (0, 1, 2), with the eigenvalues 2 + sqrt 2, 2 and 2 - sqrt 2 and the unit
eigenvectors e_1 = (1, sqrt 2, 1)/2, e_2 = (1, 0, -1)/sqrt 2 and e_3 = (1, -sqrt 2, 1)/2. The program checks the
eigenvectors, that e_1 maximizes <x, A x> on the unit sphere (on a grid), that A maps the plane H_1 = {e_1}^perp
into itself, and that e_2 maximizes <x, A x> on the unit circle of H_1.
"""

import math

import numpy as np

from mhb.figlib import figure

A = np.array([[2.0, 1.0, 0.0], [1.0, 2.0, 1.0], [0.0, 1.0, 2.0]])
R2 = math.sqrt(2)
E1 = np.array([1.0, R2, 1.0]) / 2
E2 = np.array([1.0, 0.0, -1.0]) / R2
E3 = np.array([1.0, -R2, 1.0]) / 2
for e, mu in ((E1, 2 + R2), (E2, 2.0), (E3, 2 - R2)):
    assert abs(np.linalg.norm(e) - 1) < 1e-15 and np.allclose(A @ e, mu * e)
best = max(float(x @ A @ x) for x in (np.array([math.sin(p) * math.cos(t), math.sin(p) * math.sin(t), math.cos(p)])
                                       for p in np.linspace(0, math.pi, 121) for t in np.linspace(0, 2 * math.pi, 241)))
assert best <= 2 + R2 + 1e-12 and best > 2 + R2 - 1e-3
assert abs(E1 @ (A @ E2)) < 1e-14 and abs(E1 @ (A @ E3)) < 1e-14
sub = max(float(x @ A @ x) for x in (math.cos(t) * E2 + math.sin(t) * E3 for t in np.linspace(0, 2 * math.pi, 721)))
assert abs(sub - 2) < 1e-12
S = 1.3
PLANE = [s * E2 + t * E3 for s, t in ((-S, -S), (S, -S), (S, S), (-S, S))]

ALT = ("A picture in space. A shaded square through the origin is the plane H_1. An arrow e_1 leaves the origin at a "
       "right angle to the plane. In the plane an arrow e_2 leaves the origin, and a dashed line through the origin "
       "in the plane, at a right angle to e_2, is the line H_2 spanned by e_3, which is drawn as a third arrow.")


@figure("n7-cst-steps", size=(2.8, 2.4), view=(0, 10), alt=ALT)
def steps(c):
    c.polygon3(PLANE, fill="accent", k=0.88, opacity=0.6, edge="muted")
    o = np.zeros(3)
    c.segment3(-1.25 * E3, 1.25 * E3, color="muted", width=0.6, dash="dashed")
    c.arrow3(o, 1.2 * E1, color="accent", width=1.1)
    c.label(0.8 * E1, "e_1", pos="above left", color="accent")
    c.arrow3(o, E2, color="ink", width=0.9, label="e_2")
    c.arrow3(o, E3, color="ink", width=0.9, label="e_3")
    c.point(o, r=1.2)
    c.label(PLANE[2] * 0.8, "H_1", pos="center", color="muted", size="footnotesize")
    c.label(-1.1 * E3, "H_2", pos="above", color="muted", size="footnotesize", gap=4)
