"""N2, Chapter 15, fig:sg-vector-identities.

The chain functions -> fields -> fields -> functions in R^3, with the operators grad, curl and div on the three arrows.
Two curved arrows below the chain, from the first box to the third and from the second box to the fourth, carry the
identities curl grad f = 0 and div curl F = 0. Above each operator stands the theorem that belongs to it, with the
dimension of the domain: the gradient theorem for curves, Stokes's theorem for surfaces and Gauss's theorem for
solids.

The method: plain drawing in the plane, four rounded boxes of width 1.9 at the spacing 3.0. The program checks the two
identities on a sample: for f = x^2 y z + sin(y z) and F = (x y, y z^2, x^3 z) it computes grad, curl and div by
central differences and checks that curl grad f and div curl F vanish at a few points.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

H = 1e-4


def grad(f, p):
    e = np.eye(3)
    return np.array([(f(p + H * e[i]) - f(p - H * e[i])) / (2 * H) for i in range(3)])


def jac(F, p):
    e = np.eye(3)
    return np.array([(F(p + H * e[j]) - F(p - H * e[j])) / (2 * H) for j in range(3)]).T


def curl(F, p):
    J = jac(F, p)
    return np.array([J[2, 1] - J[1, 2], J[0, 2] - J[2, 0], J[1, 0] - J[0, 1]])


def div(F, p):
    return float(np.trace(jac(F, p)))


def f(p):
    return p[0] ** 2 * p[1] * p[2] + math.sin(p[1] * p[2])


def F(p):
    return np.array([p[0] * p[1], p[1] * p[2] ** 2, p[0] ** 3 * p[2]])


for p in (np.array([0.3, -0.5, 0.8]), np.array([1.1, 0.4, -0.7])):
    assert np.linalg.norm(curl(lambda q: grad(f, q), p)) < 1e-3
    assert abs(div(lambda q: curl(F, q), p)) < 1e-3
X = [0.0, 3.0, 6.0, 9.0]
WORDS = ["functions", "vector fields", "vector fields", "functions"]
OPS = [r"\nabla", r"\operatorname{curl}", r"\operatorname{div}"]
THEOREMS = [("gradient theorem", "curves"), ("Stokes", "surfaces"), ("Gauss", "solids")]
ALT = ("Four boxes in a row: functions, vector fields, vector fields, functions. Arrows between them carry the "
       "operators nabla, curl and div. Above the three arrows: gradient theorem for curves, Stokes for surfaces, "
       "Gauss for solids. Below, a curved arrow from the first box to the third says curl of nabla equals 0, and a "
       "curved arrow from the second box to the fourth says div of curl equals 0.")


@figure("n2-vector-identities", size=(FULL, 1.9), alt=ALT)
def identities(c):
    for x, w in zip(X, WORDS):
        c.rounded_rect(x - 0.95, -0.3, x + 0.95, 0.3, 0.12, color="ink", width=0.8)
        c.text((x, 0), w)
    for x, op, (name, dim) in zip(X, OPS, THEOREMS):
        c.arrow((x + 1.0, 0), (x + 2.0, 0), color="ink", width=0.9)
        c.label((x + 1.5, 0), op, pos="below", color="ink")
        c.text((x + 1.5, 0.75), name, color="accent")
        c.text((x + 1.5, 0.48), dim, color="muted")
    for k, (lab, y) in enumerate(((r"\operatorname{curl} \nabla f = \mathbf{0}", -0.95),
                                  (r"\operatorname{div} \operatorname{curl} \mathbf{F} = 0", -1.35))):
        a, b = X[k], X[k + 2]
        t = np.linspace(0, math.pi, 41)
        pts = [((a + b) / 2 - (b - a) / 2 * math.cos(s), -0.35 - (abs(y) - 0.35) * math.sin(s)) for s in t]
        c.path(pts, color="muted", width=0.7, arrow="->")
        c.label(((a + b) / 2, y), lab, pos="below", color="muted")
