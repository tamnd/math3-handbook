"""G12, Chapter 6, fig:sutw-opening.

The ellipsoid (3/2)x^2 + y^2 + (1/2)z^2 = 1, the unit sphere, and the sphere with the part where (1/2)(x^2 - z^2) is
positive.

The program checks that the form is the sum of the two parts, that the second matrix has trace 0, and that the outline
and the drawn sections of the ellipsoid are the projections of points of it.
"""

import math

import numpy as np

from _sutw import Eye, signs
from mhb.figlib import FULL, figure, tint

Q = np.diag([1.5, 1.0, 0.5])
S0 = Q - np.trace(Q) / 3 * np.eye(3)
assert np.allclose(np.trace(Q) / 3, 1) and np.allclose(S0, np.diag([0.5, 0, -0.5])) and abs(np.trace(S0)) < 1e-12
T = np.linspace(0, 2 * math.pi, 161)
ALT = ("A long ellipsoid, then an equals sign, a round sphere, a plus sign, and a sphere on which two opposite "
       "regions round the x-axis are shaded.")


def body(c, o, half, eye):
    """The surface with the half-axes `half`, its outline and its three sections by the coordinate planes."""
    A = np.diag(1 / np.asarray(half) ** 2)
    # the outline: the points whose normal A v is perpendicular to the eye
    n = np.linalg.cholesky(np.diag(np.asarray(half) ** 2))      # v = n u with |u| = 1, normal n^-T u
    e = n.T @ np.linalg.solve(n.T, np.linalg.inv(n) @ eye.eye)
    e /= np.linalg.norm(e)
    a = np.cross(e, [0.0, 0.0, 1.0])
    a /= np.linalg.norm(a)
    u = np.outer(np.cos(T), a) + np.outer(np.sin(T), np.cross(e, a))
    v = u @ n.T
    assert np.allclose(np.einsum("ij,jk,ik->i", v, A, v), 1) and np.abs(v @ A @ eye.eye).max() < 1e-12
    line = o + eye.page(v)
    c.path(line[:-1], closed=True, color=None, fill=tint("accent", 0.88), layer=1)
    c.path(line[:-1], closed=True, color="ink", width=0.9)
    for k in range(3):
        p, q = [j for j in range(3) if j != k]
        s = np.zeros((len(T), 3))
        s[:, p], s[:, q] = half[p] * np.cos(T), half[q] * np.sin(T)
        front = s @ A @ eye.eye >= 0
        run, state = [], None
        for x, f in zip(s, front):
            if f != state and run:
                run.append(x)
                c.path(o + eye.page(run), color="muted", width=0.6 if state else 0.4, dash="solid" if state else "dashed")
                run = []
            state = f
            run.append(x)
        if len(run) > 1:
            c.path(o + eye.page(run), color="muted", width=0.6 if state else 0.4, dash="solid" if state else "dashed")


@figure("g12-sutw-opening", size=(FULL, 2.3), alt=ALT)
def picture(c):
    eye = Eye()
    half = np.array([1 / math.sqrt(1.5), 1.0, math.sqrt(2)])
    first, second, third = np.array([0.0, 0]), np.array([3.4, 0]), np.array([6.8, 0])
    body(c, first, half, eye)
    body(c, second, np.ones(3), eye)
    signs(c, lambda v: v[0] ** 2 - v[2] ** 2, eye, third)
    c.label((1.7, 0), "=", pos="center", size="large")
    c.label((5.1, 0), "+", pos="center", size="large")
    ends = [(half, first), (np.ones(3), second), (np.ones(3), third)]
    for h, o in ends:
        far = 1.06 if h[2] > 1 else 0.75                       # the arrow of x ends outside the outline
        for k, name in enumerate("xyz"):
            e = np.eye(3)[k]
            a, b = o + eye.page(h[k] * e), o + eye.page((h[k] + (far if k == 0 else 0.38)) * e)
            c.path([a, b], color="ink", width=0.6, arrow="->")
            c.label(b, name, pos=("below left", "right", "above")[k], gap=1.5, size="footnotesize")
    y = -1.62
    c.label((first[0], y), r"\frac32x^2 + y^2 + \frac12z^2", pos="below", gap=4, box=(2.6, 0.5))
    c.label((second[0], y), "x^2 + y^2 + z^2", pos="below", gap=6)
    c.label((third[0], y), r"\frac12(x^2 - z^2)", pos="below", gap=4, box=(1.7, 0.5))
