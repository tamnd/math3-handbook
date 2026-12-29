"""C17, Chapter 5, fig:mxmn-spiral. Explicit and implicit steps for the rotation A x = (-x2, x1).

The explicit step x - lambda A x = (x1 + lambda x2, x2 - lambda x1) multiplies the norm by (1 + lambda^2)^(1/2)
and turns by -arctan(lambda). The implicit step (I + lambda A)^(-1) divides the norm by (1 + lambda^2)^(1/2) and
turns by the same angle. With lambda = 0.5 and x0 = (1, 0), ten steps give the norms 1.25^5 = 3.0518 and
1.25^(-5) = 0.3277, as the functions ExplicitSteps and ImplicitEuler of examples/C17/splitting print.
"""

import numpy as np

from mhb.figlib import FULL, figure

LAM = 0.5
A = np.array([[0.0, -1.0], [1.0, 0.0]])
I2 = np.eye(2)
X0 = np.array([1.0, 0.0])


def run(m, n=10):
    pts = [X0]
    for _ in range(n):
        pts.append(m @ pts[-1])
    return pts


EXPL = run(I2 - LAM * A)
IMPL = run(np.linalg.inv(I2 + LAM * A))
assert abs(np.linalg.norm(EXPL[10]) - 3.0518) < 5e-5 and abs(1.25 ** 5 - 3.0518) < 5e-5
assert abs(np.linalg.norm(IMPL[10]) - 0.3277) < 5e-5
for k in range(11):
    assert abs(np.linalg.norm(EXPL[k]) - 1.25 ** (k / 2)) < 1e-12
    assert abs(np.linalg.norm(IMPL[k]) - 1.25 ** (-k / 2)) < 1e-12
assert np.allclose(EXPL[1], (1.0, -0.5)) and np.allclose(IMPL[1], (0.8, -0.4))
# both turn clockwise by arctan(0.5) = 26.57 degrees; x10 of the explicit run is near (-0.23, 3.04)
assert np.allclose(EXPL[10], (-0.2305, 3.0431), atol=1e-3)

ALT = ("From the point (1, 0) two polygonal paths turn clockwise around the origin. The accent path grows at "
       "each step and ends after ten steps near (-0.23, 3.04), far from the origin. The black path shrinks at "
       "each step and ends close to the origin, at a distance of about 0.33.")


@figure("c17-mxmn-spiral", size=(FULL, 3.0), alt=ALT)
def spiral(c):
    c.view(-3.0, 3.3, -2.3, 3.4)
    c.segment((-2.9, 0), (3.2, 0), color="muted", width=0.4)
    c.segment((0, -2.2), (0, 3.3), color="muted", width=0.4)
    c.path([tuple(p) for p in EXPL], color="accent", width=1.0)
    for p in EXPL[1:]:
        c.point(tuple(p), r=1.3, color="accent")
    c.path([tuple(p) for p in IMPL], color="ink", width=1.0)
    for p in IMPL[1:]:
        c.point(tuple(p), r=1.0)
    c.point(tuple(X0), r=1.6)
    c.label(tuple(X0), "x_0", pos="above right", gap=3)
    c.label(tuple(EXPL[10]), r"x_{10} \text{ explicit}", pos="above left", color="accent", gap=3)
    c.label((-0.75, 0.75), r"\text{implicit}", pos="center")
