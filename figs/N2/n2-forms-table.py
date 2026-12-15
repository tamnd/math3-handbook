"""N2, Chapter 16, fig:df-forms-table.

Two rows of four boxes. The top row holds the forms on R^3 of degree 0, 1, 2 and 3, joined by arrows labelled d. The
bottom row holds what they match: functions f, vector fields F, vector fields F and functions g, joined by arrows
labelled grad, curl and div. Between the rows, a vertical line under each top box names the match: f, the work form
F_1 dx + F_2 dy + F_3 dz, the flux form F_1 dy ^ dz + F_2 dz ^ dx + F_3 dx ^ dy, and g dx ^ dy ^ dz.

The method: plain drawing in the plane, eight rounded boxes of width 1.9 at the spacing 3.0. The program checks the
square that the figure claims in the middle: for the sample field F = (x y, y z^2, x^3 z), the coefficients of d of
the work form, computed by central differences in the basis dy ^ dz, dz ^ dx, dx ^ dy, equal curl F at a few points,
and the coefficient of d of the flux form equals div F.
"""

import numpy as np

from mhb.figlib import FULL, figure

H = 1e-5


def F(p):
    return np.array([p[0] * p[1], p[1] * p[2] ** 2, p[0] ** 3 * p[2]])


def jac(p):
    e = np.eye(3)
    return np.array([(F(p + H * e[j]) - F(p - H * e[j])) / (2 * H) for j in range(3)]).T


for p in (np.array([0.3, -0.5, 0.8]), np.array([1.1, 0.4, -0.7])):
    J = jac(p)
    x, y, z = p
    # d(F1 dx + F2 dy + F3 dz): the coefficient of dy^dz is d_y F3 - d_z F2, and so on.
    dwork = np.array([J[2, 1] - J[1, 2], J[0, 2] - J[2, 0], J[1, 0] - J[0, 1]])
    curl = np.array([0 - 2 * y * z, 0 - 3 * x ** 2 * z, 0 - x])
    assert np.allclose(dwork, curl, atol=1e-6)
    assert abs(np.trace(J) - (y + z ** 2 + x ** 3)) < 1e-6
X = [0.0, 3.0, 6.0, 9.0]
TOP = ["0-forms", "1-forms", "2-forms", "3-forms"]
BOTTOM = ["functions", "vector fields", "vector fields", "functions"]
OPS = [r"\nabla", r"\operatorname{curl}", r"\operatorname{div}"]
MATCH = ["f", r"F_1 \, dx + \cdots", r"F_1 \, dy \wedge dz + \cdots", r"g \, dx \wedge dy \wedge dz"]
WORDS = ["", "work form", "flux form", ""]
ALT = ("Two rows of four boxes. Top row: 0-forms, 1-forms, 2-forms, 3-forms, joined by arrows labelled d. Bottom row: "
       "functions, vector fields, vector fields, functions, joined by arrows labelled nabla, curl and div. Vertical "
       "lines join each top box to the box below it and carry the match: f; the work form F1 dx plus the other "
       "terms; the flux form F1 dy wedge dz plus the other terms; g dx wedge dy wedge dz.")


@figure("n2-forms-table", size=(FULL, 1.9), alt=ALT)
def forms_table(c):
    for row, words, ops, y in ((0, TOP, ["d"] * 3, 1.6), (1, BOTTOM, OPS, 0.0)):
        for x, w in zip(X, words):
            c.rounded_rect(x - 0.95, y - 0.3, x + 0.95, y + 0.3, 0.12, color="ink", width=0.8)
            c.text((x, y), w)
        for x, op in zip(X, ops):
            c.arrow((x + 1.0, y), (x + 2.0, y), color="accent" if row == 0 else "ink", width=0.9)
            c.label((x + 1.5, y), op, pos="above", color="accent" if row == 0 else "ink")
    for x, m, w in zip(X, MATCH, WORDS):
        c.segment((x, 1.28), (x, 0.32), color="muted", width=0.6, dash="dashed")
        c.label((x, 0.92), m, pos="right", size="small", color="muted")
        if w:
            c.text((x, 0.62), w, pos="right", size="small", color="muted")
