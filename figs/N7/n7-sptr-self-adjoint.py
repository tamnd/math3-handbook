"""N7, Chapter 8, fig:sptr-self-adjoint. The values <x, T x> of a symmetric 2 x 2 matrix on unit vectors.

T has the rows (2, 1) and (1, 0). On x = (cos t, sin t), <x, T x> = 2 cos^2 t + 2 sin t cos t = 1 + cos 2t + sin 2t,
which runs between a = 1 - sqrt 2 and b = 1 + sqrt 2, the eigenvalues of T. The greatest value is taken at t = pi/8,
the least at t = 5 pi/8. The program checks the formula, the eigenvalues and the two angles.
"""

import math

import numpy as np

from mhb.figlib import figure

T = np.array([[2.0, 1.0], [1.0, 0.0]])
A_, B_ = 1 - math.sqrt(2), 1 + math.sqrt(2)
TMAX, TMIN = math.pi / 8, 5 * math.pi / 8


def q(t):
    x = np.array([math.cos(t), math.sin(t)])
    return float(x @ T @ x)


GRID = np.linspace(0, math.pi, 2001)
assert all(abs(q(t) - (1 + math.cos(2 * t) + math.sin(2 * t))) < 1e-12 for t in GRID)
assert np.allclose(np.linalg.eigvalsh(T), [A_, B_])
assert abs(q(TMAX) - B_) < 1e-12 and abs(q(TMIN) - A_) < 1e-12
assert A_ - 1e-12 <= min(map(q, GRID)) and max(map(q, GRID)) <= B_ + 1e-12

ALT = ("The graph of the value against the angle theta from 0 to pi: a sine wave that starts at 2, rises to its top "
       "1 + sqrt 2, about 2.41, at pi/8, falls to its bottom 1 - sqrt 2, about -0.41, at 5 pi/8, and returns to 2 "
       "at pi. Two dashed horizontal lines mark the top and the bottom, and dots mark the two angles.")


@figure("n7-sptr-self-adjoint", size=(3.4, 2.0), aspect="auto", alt=ALT)
def self_adjoint(c):
    c.axes(0, 3.4, -0.8, 2.8, xlabel=r"\theta", ylabel="", xticks=[], yticks=[1, 2], over=0.06)
    for v, name in ((B_, "b"), (A_, "a")):
        c.segment((0, v), (math.pi, v), color="muted", width=0.6, dash="dashed")
        c.label((math.pi, v), name, pos="right", size="scriptsize", gap=2)
    c.function(q, 0, math.pi, n=200, color="accent", width=1.1)
    c.point((TMAX, B_), color="accent")
    c.point((TMIN, A_), color="accent")
    c.label((math.pi, 0), r"\pi", pos="below", size="scriptsize", gap=3)
    c.segment((math.pi, -0.06), (math.pi, 0.06), color="ink", width=0.5)
