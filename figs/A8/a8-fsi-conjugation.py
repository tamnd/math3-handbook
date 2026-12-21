"""A8, Chapter 10, fig:fsi-conjugation. Complex conjugation permutes the rows and the columns of the table of A_4.

The program takes the table X of A_4 on the classes 1, (1 2)(3 4), (1 2 3), (1 3 2). It checks that X is invertible,
that the conjugate of X is X with the rows chi_2, chi_3 swapped (alpha), and also X with the columns of (1 2 3),
(1 3 2) swapped (beta). So alpha and beta each fix two of the four lines, as Brauer's permutation lemma says.
"""

import cmath
import math

import numpy as np

from mhb.figlib import figure, tint

W = cmath.exp(2j * math.pi / 3)
VAL = {"\\omega": W, "\\omega^2": W * W}
ROWS = ["1", "\\chi_2", "\\chi_3", "\\psi"]
COLS = ["1", "(1\\,2)(3\\,4)", "(1\\,2\\,3)", "(1\\,3\\,2)"]
TAB = [["1", "1", "1", "1"], ["1", "1", "\\omega", "\\omega^2"], ["1", "1", "\\omega^2", "\\omega"],
       ["3", "-1", "0", "0"]]
X = np.array([[VAL.get(v, None) if v in VAL else int(v) for v in row] for row in TAB], dtype=complex)
assert abs(np.linalg.det(X)) > 1e-6
ALPHA, BETA = [0, 2, 1, 3], [0, 1, 3, 2]
assert np.allclose(X.conj(), X[ALPHA, :]) and np.allclose(X.conj(), X[:, BETA])
FIX_A = sum(1 for i, a in enumerate(ALPHA) if a == i)
FIX_B = sum(1 for i, b in enumerate(BETA) if b == i)
assert FIX_A == FIX_B == 2

ALT = ("The character table of A 4 with rows 1, chi 2, chi 3, psi and columns 1, (1 2)(3 4), (1 2 3), (1 3 2). "
       "The rows chi 2 and chi 3 are tinted and joined by a double arrow on the left; the columns of (1 2 3) and "
       "(1 3 2) are tinted and joined by a double arrow above. Complex conjugation swaps each pair.")

CW, RH = 1.45, 0.5


@figure("a8-fsi-conjugation", size=(4.0, 2.0), alt=ALT)
def conjugation(c):
    xs = [CW * (j + 0.5) for j in range(4)]
    ys = [-RH * (i + 0.5) for i in range(4)]
    for i in (1, 2):
        c.region([(0, ys[i] - RH / 2), (4 * CW, ys[i] - RH / 2), (4 * CW, ys[i] + RH / 2), (0, ys[i] + RH / 2)],
                 color="accent", k=0.88)
    for j in (2, 3):
        c.path([(xs[j] - CW / 2 + 0.04, 0), (xs[j] + CW / 2 - 0.04, 0), (xs[j] + CW / 2 - 0.04, -4 * RH),
                (xs[j] - CW / 2 + 0.04, -4 * RH)], color=None, closed=True, fill=tint("accent", 0.93), layer=0)
    for x, h in zip(xs, COLS):
        c.label((x, 0.3), h, pos="center", size="scriptsize")
    c.segment((-0.9, 0), (4 * CW, 0), color="muted", width=0.4)
    c.segment((0, 0.55), (0, -4 * RH), color="muted", width=0.4)
    for y, name, row in zip(ys, ROWS, TAB):
        c.label((-0.4, y), name, pos="center", size="footnotesize")
        for x, v in zip(xs, row):
            c.label((x, y), v, pos="center", size="footnotesize")
    arc = [(-1.0 - 0.35 * math.sin(math.radians(t)), ys[1] + (ys[2] - ys[1]) * 0.5 * (1 - math.cos(math.radians(t))))
           for t in range(10, 171, 5)]
    c.path(arc, color="accent", width=0.6, arrow="<->")
    c.label((-1.4, (ys[1] + ys[2]) / 2), "\\alpha", pos="left", size="footnotesize", color="accent")
    top = [(xs[2] + (xs[3] - xs[2]) * 0.5 * (1 - math.cos(math.radians(t))), 0.6 + 0.35 * math.sin(math.radians(t)))
           for t in range(10, 171, 5)]
    c.path(top, color="accent", width=0.6, arrow="<->")
    c.label(((xs[2] + xs[3]) / 2, 0.98), "\\beta", pos="above", size="footnotesize", color="accent")
