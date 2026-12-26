"""G16, Chapter 1, fig:slin-eigenvalues. The eigenvalues of three matrices of Sp(4) and the unit circle.

The first matrix turns the plane of (q_1, p_1) by 50 and that of (q_2, p_2) by 125 degrees. The second is
diag(9/5, -3/2, 5/9, -2/3). The third is diag(A, A^{-T}), where A is a rotation by 35 degrees times 8/5. The program
asserts that they are symplectic and computes the points from the matrices.
"""

import math

import numpy as np

from mhb.figlib import figure

J0 = np.block([[np.zeros((2, 2)), -np.eye(2)], [np.eye(2), np.zeros((2, 2))]])
a, b, e = math.radians(50), math.radians(125), math.radians(35)
C, S = np.diag([math.cos(a), math.cos(b)]), np.diag([math.sin(a), math.sin(b)])
A = 1.6 * np.array([[math.cos(e), -math.sin(e)], [math.sin(e), math.cos(e)]])
MATS = (np.block([[C, -S], [S, C]]), np.diag([9 / 5, -3 / 2, 5 / 9, -2 / 3]),
        np.block([[A, np.zeros((2, 2))], [np.zeros((2, 2)), np.linalg.inv(A).T]]))
VALUES = []
for P in MATS:
    assert np.max(abs(P.T @ J0 @ P - J0)) < 1e-12
    ev = np.linalg.eigvals(P)
    for w in ev:   # each value comes with its inverse and its conjugate
        assert min(abs(ev - 1 / w)) < 1e-9 and min(abs(ev - np.conj(w))) < 1e-9
    VALUES.append(ev)
assert np.max(abs(abs(VALUES[0]) - 1)) < 1e-9 and np.max(abs(VALUES[1].imag)) < 1e-9

LAM = 1.6 * np.exp(1j * e)
assert min(abs(VALUES[2] - LAM)) < 1e-9
ALT = ("Three panels with a unit circle in the complex plane. The first has four points on the circle, in two "
       "conjugate pairs. The second has four points on the real line, two inside and two outside the circle. The "
       "third has four points on two dashed lines through 0, two of them inside and two outside.")


def xy(w):
    return w.real, w.imag


@figure("g16-slin-eigenvalues", size=(5.2, 1.95), panels=3, alt=ALT)
def eigenvalues(*cs):
    for c, ev in zip(cs, VALUES):
        c.view(-2.05, 2.25, -1.6, 1.75)
        c.axes(-2, 2, -1.5, 1.5, xlabel="", ylabel="", xticks=(), yticks=(), over=0.15, zero="")
        c.circle((0, 0), 1, color="ink", width=0.8)
    one = np.exp(1j * a)
    two = np.exp(1j * b)
    cs[0].point(xy(one), r"\lambda", pos="above right", color="series1")
    cs[0].point(xy(1 / one), r"1/\lambda = \bar\lambda", pos="below right", color="series1")
    cs[0].point(xy(two), r"\kappa", pos="above left", color="series2")
    cs[0].point(xy(1 / two), r"\bar\kappa", pos="below left", color="series2")
    for x, s, p, col in ((9 / 5, r"\lambda", "above", "series1"), (5 / 9, r"1/\lambda", "above", "series1"),
                         (-3 / 2, r"\kappa", "above", "series2"), (-2 / 3, "", "above", "series2")):
        assert min(abs(VALUES[1] - x)) < 1e-9
        cs[1].point((x, 0), s, pos=p, color=col, size="footnotesize")
    cs[1].label((-0.53, 0.36), r"1/\kappa", pos="center", color="series2", size="footnotesize")
    c = cs[2]
    for w in (LAM, np.conj(LAM)):
        c.helper((0, 0), xy(w))
    c.point(xy(LAM), r"\lambda", pos="right", color="series1")
    c.point(xy(np.conj(LAM)), r"\bar\lambda", pos="right", color="series1")
    c.point(xy(1 / np.conj(LAM)), color="series1")
    c.label((0.3, 0.6), r"1/\bar\lambda", pos="center", color="series1", size="footnotesize")
    c.point(xy(1 / LAM), color="series1")
    c.label((0.3, -0.6), r"1/\lambda", pos="center", color="series1", size="footnotesize")
