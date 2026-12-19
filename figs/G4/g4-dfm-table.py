"""G4, Chapter 8, fig:dfm-table.

The exterior derivative on R^3 as one table with three worked rows. The top row is the chain
Omega^0 -> Omega^1 -> Omega^2 -> Omega^3 of the forms on R^3, with d on each arrow and the gradient, the curl and the
divergence under it. Each lower row follows one form along the chain: f = x^2 y + z, with df = 2xy dx + x^2 dy + dz
and d(df) = 0; the work form -y dx + x dy of the rotation field, with d of it 2 dx^dy, the flux form of the curl
(0, 0, 2), and d of that 0; and the flux form x dy^dz + y dz^dx + z dx^dy of the position field, with d of it
3 dx^dy^dz, the divergence 3 times the volume form.

The program checks each entry by central differences: the gradient of f, the curl of each field, the divergence of
each field, and that curl grad f = 0 and div curl F = 0 at sample points.
"""

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import BACK, tint

H = 1e-5


def grad(f, p):
    p = np.asarray(p, float)
    return np.array([(f(p + H * e) - f(p - H * e)) / (2 * H) for e in np.eye(3)])


def jac(F, p):
    p = np.asarray(p, float)
    return np.array([(F(p + H * e) - F(p - H * e)) / (2 * H) for e in np.eye(3)]).T


def curl(F, p):
    J = jac(F, p)
    return np.array([J[2, 1] - J[1, 2], J[0, 2] - J[2, 0], J[1, 0] - J[0, 1]])


def div(F, p):
    return float(np.trace(jac(F, p)))


def f(p):
    return p[0] ** 2 * p[1] + p[2]


def rot(p):
    return np.array([-p[1], p[0], 0.0])


def pos(p):
    return np.asarray(p, float)


SAMPLES = [(0.3, -1.2, 0.7), (1.1, 0.4, -0.5), (-0.8, 2.0, 1.3)]
for p in SAMPLES:
    x, y, z = p
    assert np.allclose(grad(f, p), [2 * x * y, x * x, 1], atol=1e-8)
    assert np.allclose(curl(lambda q: grad(f, q), p), 0, atol=1e-4)
    assert np.allclose(curl(rot, p), [0, 0, 2], atol=1e-8)
    assert abs(div(lambda q: np.array([0.0, 0.0, 2.0]), p)) < 1e-12
    assert abs(div(pos, p) - 3) < 1e-8
    assert abs(div(lambda q: curl(rot, q), p)) < 1e-6
XS = [0.0, 3.4, 6.8, 10.2]
ROWS = [-1.05, -1.75, -2.45]
ALT = ("A table. The top row has four boxes, the forms of degree 0, 1, 2 and 3, joined by arrows marked d, with "
       "the words gradient, curl and divergence under the arrows. Three rows below follow a function, a 1-form and "
       "a 2-form along the chain, and each row ends in zero or in a multiple of the volume form.")


@figure("g4-dfm-table", size=(FULL, 1.9), alt=ALT)
def table(c):
    c.view(-1.45, 11.65, -2.8, 0.45)
    names = [r"\Omega^0(\mathbb{R}^3)", r"\Omega^1(\mathbb{R}^3)", r"\Omega^2(\mathbb{R}^3)",
             r"\Omega^3(\mathbb{R}^3)"]
    for x, s in zip(XS, names):
        c.rounded_rect(x - 1.05, -0.3, x + 1.05, 0.3, 0.12, color="ink", width=0.6, fill=tint("series1", 0.85),
                       layer=BACK)
        c.label((x, 0), s, pos="center", size="footnotesize")
    for x0, x1, op in zip(XS, XS[1:], ("grad", "curl", "div")):
        c.arrow((x0 + 1.15, 0), (x1 - 1.15, 0), color="series1", width=0.8)
        c.label(((x0 + x1) / 2, 0), "d", pos="above", gap=2.5, size="footnotesize", color="series1")
        c.text(((x0 + x1) / 2, 0), op, pos="below", gap=2.5, size="scriptsize", color="muted")
    rows = [
        [r"x^2 y + z", r"2xy \, dx + x^2 dy + dz", "0", None],
        [None, r"-y \, dx + x \, dy", r"2 \, dx \wedge dy", "0"],
        [None, None, r"x \, dy \wedge dz + \dots", r"3 \, dx \wedge dy \wedge dz"],
    ]
    for y, row in zip(ROWS, rows):
        cells = [(x, s) for x, s in zip(XS, row) if s is not None]
        for x, s in cells:
            c.label((x, y), s, pos="center", size="scriptsize")
        for (x0, _), (x1, _) in zip(cells, cells[1:]):
            c.arrow((x0 + 1.2, y), (x1 - 1.2, y), color="muted", width=0.5)
    for y in (-0.62, -1.4, -2.1):
        c.segment((-1.4, y), (11.6, y), color="light", width=0.4)
