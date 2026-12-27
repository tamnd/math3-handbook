"""G16, Chapter 10, fig:nsqz-cylinders. Shadows of the unit ball of R^4 and of two linear symplectic images.

The program asserts that both maps are symplectic, that the shadow in (a) has the area pi, and that random linear
symplectic maps give no smaller shadow on the plane (q1, p1).
"""

import math

import numpy as np

from mhb.figlib import figure

OMEGA = np.zeros((4, 4))                       # coordinates (q1, p1, q2, p2)
for i in (0, 2):
    OMEGA[i, i + 1], OMEGA[i + 1, i] = 1, -1
symplectic = lambda A: np.allclose(A.T @ OMEGA @ A, OMEGA, atol=1e-8)


def shadow(A, i, j, n=145):
    """The boundary of the shadow of A(ball) on the plane of the coordinates i and j."""
    B = A[[i, j]]
    w, v = np.linalg.eigh(B @ B.T)
    t = np.linspace(0, 2 * math.pi, n)
    return (v @ (np.sqrt(w)[:, None] * np.array([np.cos(t), np.sin(t)]))).T, math.pi * math.sqrt(np.prod(w))


a0 = math.radians(25)
turn = np.eye(4)
turn[:2, :2] = [[math.cos(a0), -math.sin(a0)], [math.sin(a0), math.cos(a0)]]
STRETCH = turn @ np.diag([2, 0.5, 1, 1])
QUARTER = np.diag([0.25, 4, 0.25, 4])
assert symplectic(STRETCH) and symplectic(QUARTER)
assert math.isclose(shadow(STRETCH, 0, 1)[1], math.pi) and math.isclose(shadow(QUARTER, 0, 2)[1], math.pi / 16)
rng = np.random.default_rng(1)
for _ in range(300):
    A = np.eye(4)
    for _ in range(4):
        S = rng.normal(size=(4, 4))
        S = S + S.T                            # the linear flow of a quadratic function, by its Cayley transform
        M = 0.2 * OMEGA @ S
        if abs(np.linalg.det(np.eye(4) - M)) > 1e-2:
            A = A @ np.linalg.solve(np.eye(4) - M, np.eye(4) + M)
    assert np.allclose(A.T @ OMEGA @ A, OMEGA, atol=1e-5 * np.abs(A).max()**2)
    assert shadow(A, 0, 1)[1] >= math.pi * (1 - 1e-6)

ALT = ("Two panels with axes. On the left a blue circle of radius 1 and a long orange ellipse, turned a little, that "
       "leaves the circle at two ends. On the right the same blue circle and a small orange circle of a quarter of the "
       "radius with the same center.")


@figure("g16-nsqz-cylinders", size=(5.0, 2.4), panels=2, share=True, alt=ALT)
def draw(a, b):
    for p, y, A, j in ((a, "p_1", STRETCH, 1), (b, "q_2", QUARTER, 2)):
        p.axes(-2, 2, -1.3, 1.3, xlabel="q_1", ylabel=y, xticks=(-1, 1), yticks=(), zero="", over=0.25)
        p.circle((0, 0), 1, color="series1", width=1.2)
        curve = shadow(A, 0, j)[0]
        p.region(curve, color="series2", k=0.8)
        p.path(curve, color="series2", width=1.3)
        p.view(-2.35, 2.6, -1.45, 1.8)
