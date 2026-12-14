"""A1, Chapter 11, fig:normal-vs-qr. The error of the normal equations and of QR against the condition number.

The method: for each degree d = 1, ..., 13 the program fits a polynomial of degree d to 21 equally spaced points of
[0, 1] with exact data y_i = 1 + t_i + ... + t_i^d, so that the exact coefficients are all 1 and the residual is 0. It
solves once by the normal equations (A^T A x = A^T y with numpy.linalg.solve) and once by QR (numpy.linalg.qr and a
triangular solve), and plots the relative error |x - 1| / |1| of each against the condition number of A
(numpy.linalg.cond, the ratio of the largest and the smallest singular value), both on scales of powers of 10. It
checks that the QR error stays below 1e-6 while the normal equations error passes 1e-3 once the condition number passes
1e7, and that the normal equations are never more accurate than 10 times the QR error at a condition number above 100.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

T = np.linspace(0, 1, 21)
ROWS = []
for d in range(1, 14):
    a = np.vander(T, d + 1, increasing=True)
    x = np.ones(d + 1)
    y = a @ x
    kappa = float(np.linalg.cond(a))
    xn = np.linalg.solve(a.T @ a, a.T @ y)
    q, r = np.linalg.qr(a)
    xq = np.linalg.solve(r, q.T @ y)
    en = float(np.linalg.norm(xn - x) / np.linalg.norm(x))
    eq = float(np.linalg.norm(xq - x) / np.linalg.norm(x))
    ROWS.append((kappa, max(en, 1e-17), max(eq, 1e-17)))
assert all(eq < 1e-6 for _, _, eq in ROWS)
assert all(en > 1e-3 for k, en, _ in ROWS if k > 1e7)
assert all(en > 0.1 * eq for k, en, eq in ROWS if k > 100)
ALT = ("A plot on scales of powers of 10: the condition number of the matrix across, from about 1 to 10 to the power "
       "10, and the relative error up. The points of QR climb slowly and stay below 10 to the power -6. The points of "
       "the normal equations climb about twice as fast and reach errors near 1 and above at the right.")


@figure("a1-normal-vs-qr", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def normal_vs_qr(c):
    c.axes(0, 10.3, -17, 2, xlabel=r"\kappa(A)", ylabel="", xticks=list(range(0, 11, 2)), yticks=list(range(-16, 2, 4)),
           xticklabels=["1"] + [rf"$10^{{{k}}}$" for k in range(2, 11, 2)],
           yticklabels=[rf"$10^{{{k}}}$" if k else "1" for k in range(-16, 2, 4)], grid=True, origin=(0, -17),
           zero="")
    c.text((0, 2.9), "relative error", pos="right", size="footnotesize")
    for idx, color, words in ((1, "accent", "normal equations"), (2, "ink", "QR")):
        pts = [(math.log10(row[0]), math.log10(row[idx])) for row in ROWS]
        c.polyline(pts, color=color, width=0.8)
        for p in pts:
            c.point(p, color=color, r=1.5)
        c.text((pts[-1][0] + 0.15, pts[-1][1]), words, pos="right", color=color, size="footnotesize")
