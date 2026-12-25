"""A1, Chapter 9, fig:euler-vs-exact. Euler's method on the center x' = J x against the exact solution.

J = [[0, -1], [1, 0]], x0 = (1, 0). Euler's method x_{k+1} = (I + h J) x_k for h = 0.25 (25 steps, dots) and
h = 0.1 (63 steps, a line), and the exact samples e^{khJ} x0 for h = 0.25 on the unit circle (accent). Each Euler
step multiplies the length by sqrt(1 + h^2). The method: the program iterates the Euler matrix, asserts the growth
factor at each step and the final lengths 2.1336 and 1.3681, and takes the exact samples as rotations.
"""

import math

import numpy as np

from mhb.figlib import figure, style

J = np.array([[0.0, -1.0], [1.0, 0.0]])
X0 = np.array([1.0, 0.0])


def euler(h, n):
    xs = [X0]
    for _ in range(n):
        xs.append((np.eye(2) + h * J) @ xs[-1])
    return np.array(xs)


BIG, SMALL = euler(0.25, 25), euler(0.1, 63)
for xs, h in ((BIG, 0.25), (SMALL, 0.1)):
    r = np.linalg.norm(xs, axis=1)
    assert np.allclose(r[1:] / r[:-1], math.sqrt(1 + h * h))
assert abs(np.linalg.norm(BIG[-1]) - 2.1336) < 1e-4 and abs(np.linalg.norm(SMALL[-1]) - 1.3681) < 1e-4
EXACT = np.array([[math.cos(0.25 * k), math.sin(0.25 * k)] for k in range(26)])
R = 2.3
ALT = ("A unit circle with evenly spaced dots on it, and two spirals that start at (1, 0) and wind outward away from "
       "the circle. The one with step 0.25, drawn with a dot at each step, grows faster than the one with step 0.1, "
       "drawn as a line without dots.")


@figure("a1-euler-vs-exact", size=(3.0, 3.0), alt=ALT)
def euler_vs_exact(c):
    c.view(-R, R, -R, R)
    c.segment((-R, 0), (R, 0), color="light", width=style.GRID)
    c.segment((0, -R), (0, R), color="light", width=style.GRID)
    c.circle((0, 0), 1.0, color="accent", width=style.VECTOR)
    for p in EXACT:
        c.point(tuple(p), color="accent", r=1.2)
    c.path([tuple(p) for p in SMALL], color="muted", width=style.VECTOR)
    c.path([tuple(p) for p in BIG], color="ink", width=style.CTRL)
    for p in BIG:
        c.point(tuple(p), color="ink", r=1.2)
    c.label(tuple(BIG[-1]), r"h = 0.25", pos="right", size="footnotesize")
    c.label(tuple(SMALL[-1]), r"h = 0.1", pos="above right", color="muted", size="footnotesize")
    c.label((0.0, -1.0), r"e^{khJ}\mathbf{x}_0", pos="above", color="accent", size="footnotesize")
