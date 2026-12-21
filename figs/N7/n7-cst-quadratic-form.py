"""N7, Chapter 10, fig:cst-quadratic-form. A symmetric 2 x 2 matrix, its ellipse and its quadratic form.

A has the rows (1, 2) and (2, 1), with the eigenvalues 3 and -1 and the unit eigenvectors (1, 1)/sqrt 2 and
(-1, 1)/sqrt 2. On x = (cos t, sin t), <x, A x> = 1 + 2 sin 2t, with the greatest value 3 at t = pi/4 and the least
value -1 at t = 3 pi/4. A maps the unit circle onto an ellipse with the half axes 3 and 1 along the eigenvectors.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

A = np.array([[1.0, 2.0], [2.0, 1.0]])
V1 = np.array([1.0, 1.0]) / math.sqrt(2)
V2 = np.array([-1.0, 1.0]) / math.sqrt(2)
assert np.allclose(A @ V1, 3 * V1) and np.allclose(A @ V2, -V2)
T = np.linspace(0, 2 * math.pi, 721)
CIRCLE = np.stack([np.cos(T), np.sin(T)], axis=1)
ELLIPSE = CIRCLE @ A.T
NORMS = np.linalg.norm(ELLIPSE, axis=1)
assert abs(NORMS.max() - 3) < 1e-4 and abs(NORMS.min() - 1) < 1e-4


def q(t):
    x = np.array([math.cos(t), math.sin(t)])
    return float(x @ A @ x)


GRID = np.linspace(0, math.pi, 2001)
assert all(abs(q(t) - (1 + 2 * math.sin(2 * t))) < 1e-12 for t in GRID)
assert abs(max(map(q, GRID)) - 3) < 1e-9 and abs(min(map(q, GRID)) + 1) < 1e-9
assert abs(q(math.pi / 4) - 3) < 1e-12 and abs(q(3 * math.pi / 4) + 1) < 1e-12

ALT = ("Two panels. Left: the unit circle, drawn thin, and its image under A, an ellipse tilted by 45 degrees that "
       "reaches the distance 3 along the diagonal y = x and the distance 1 along the other diagonal. Two arrows "
       "mark the unit eigenvectors on the two diagonals. Right: the graph of 1 + 2 sin 2 theta for theta from 0 to "
       "pi, a sine wave that starts at 1, rises to 3 at pi/4, falls to -1 at 3 pi/4 and returns to 1 at pi, with "
       "dots at the top and the bottom.")


@figure("n7-cst-quadratic-form", size=(FULL * 0.95, 2.2), panels=2, aspect="auto", share=False, ratios=(1, 1.3), alt=ALT)
def quadratic_form(a, b):
    a.aspect = "equal"
    a.view(-2.4, 2.4, -2.4, 2.4)
    a.segment((-2.3, 0), (2.3, 0), color="muted", width=0.4)
    a.segment((0, -2.3), (0, 2.3), color="muted", width=0.4)
    a.circle((0, 0), 1, color="muted", width=0.6)
    a.curve(ELLIPSE, color="accent", width=1.1)
    a.arrow((0, 0), tuple(V1), color="ink", width=0.9)
    a.arrow((0, 0), tuple(V2), color="ink", width=0.9)
    a.label(tuple(0.55 * V1), "v_1", pos="below right", gap=2)
    a.label(tuple(0.55 * V2), "v_2", pos="below left", gap=2)
    a.label(tuple(3 * V1), "3", pos="above right", size="scriptsize", gap=2)
    b.axes(0, 3.4, -1.4, 3.4, xlabel=r"\theta", ylabel="", xticks=[], yticks=[-1, 1, 3], over=0.06)
    b.function(q, 0, math.pi, n=200, color="accent", width=1.1)
    b.point((math.pi / 4, 3), color="accent")
    b.point((3 * math.pi / 4, -1), color="accent")
    b.label((math.pi / 4, 0), r"\pi/4", pos="below", size="scriptsize", gap=3)
    b.label((3 * math.pi / 4, 0), r"3\pi/4", pos="above", size="scriptsize", gap=3)
    b.label((math.pi, 0), r"\pi", pos="below", size="scriptsize", gap=3)
    for x in (math.pi / 4, 3 * math.pi / 4, math.pi):
        b.segment((x, -0.06), (x, 0.06), color="ink", width=0.5)
