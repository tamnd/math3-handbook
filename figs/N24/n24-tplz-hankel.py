"""N24, Chapter 10, fig:tplz-hankel. Singular values of Hankel matrices.

All four matrices are positive or symmetric, so the singular values are the absolute values of the eigenvalues. For
a(z) = e^z the entries are 1/(j + k + 1)!. The ninth value is near 10^(-19), so the program finds the eigenvalues of
the corner of size 14 with Jacobi rotations in decimals of 60 digits. For the corners of the Hilbert matrix it uses an
iteration with 40 columns. It checks the values 1.907, 2.274 and 2.501 of the text for n = 20, 200 and 2000.
"""

import math
from decimal import Decimal, getcontext

import numpy as np

from mhb.figlib import FULL, figure

getcontext().prec = 60
M = 9


def jacobi(a):
    n = len(a)
    for _ in range(12):
        for p in range(n):
            for q in range(p + 1, n):
                if a[p][q] == 0:
                    continue
                t = (a[q][q] - a[p][p]) / (2 * a[p][q])
                t = (1 if t >= 0 else -1) / (abs(t) + (t * t + 1).sqrt())
                c = 1 / (t * t + 1).sqrt()
                s = t * c
                for k in range(n):
                    a[k][p], a[k][q] = c * a[k][p] - s * a[k][q], s * a[k][p] + c * a[k][q]
                for k in range(n):
                    a[p][k], a[q][k] = c * a[p][k] - s * a[q][k], s * a[p][k] + c * a[q][k]
    assert max(abs(a[i][j]) for i in range(n) for j in range(n) if i != j) < Decimal("1e-45")
    return sorted((abs(a[i][i]) for i in range(n)), reverse=True)


def hilbert(n):
    i = np.arange(n)
    h = 1.0 / (i[:, None] + i[None, :] + 1)
    if n <= 40:
        return np.linalg.eigvalsh(h)[::-1][:M]
    q = np.cos(np.pi * (i[:, None] + 0.5) * np.arange(40)[None, :] / n)
    for _ in range(6):
        q = np.linalg.qr(h @ q)[0]
    return np.linalg.eigvalsh(q.T @ h @ q)[::-1][:M]


SMOOTH = [float(s) for s in
          jacobi([[Decimal(1) / math.factorial(j + k + 1) for k in range(14)] for j in range(14)])[:M]]
CORNERS = {n: hilbert(n) for n in (20, 200, 2000)}
for _n, _s in ((20, 1.907), (200, 2.274), (2000, 2.501)):
    assert abs(CORNERS[_n][0] - _s) < 5.1e-4
assert abs(CORNERS[2000][8] / 1.02675616e-3 - 1) < 1e-6
assert abs(SMOOTH[0] - 1.258367) < 1e-6 and 1e-19 < SMOOTH[8] < 1e-18
assert all(a < b < c < d for a, b, c, d in zip(SMOOTH, *(CORNERS[n] for n in (20, 200, 2000))))

ALT = ("Four sequences of dots for k = 1 to 9 on a logarithmic scale from 10 to the power -20 up to 10. All start between 1.2 and "
       "2.5. The lowest one, for the symbol e^z, falls faster and faster and is near 10 to the power -19 at 9. The three "
       "others, for the Hilbert corners of the sizes 20, 200 and 2000, fall much more slowly. At 9 they are near 10 to the "
       "power -8, 4 times 10 to the power -5, and 10 to the power -3.")


@figure("n24-tplz-hankel", size=(FULL * 0.8, 2.8), aspect="auto", alt=ALT)
def hankel(c):
    c.axes(0, M + 0.9, -20, 1, xlabel="k", ylabel="s_k", xticks=list(range(1, M + 1)), yticks=[-20, -15, -10, -5, 0],
           yticklabels=["10^{-20}", "10^{-15}", "10^{-10}", "10^{-5}", "1"], over=0.5, zero="", origin=(0, -20))
    rows = [(SMOOTH, "series1", "e^z")] + [(CORNERS[n], col, str(n)) for n, col in
                                           ((20, "series2"), (200, "series3"), (2000, "series4"))]
    for v, col, name in rows:
        pts = [(k + 1, math.log10(s)) for k, s in enumerate(v)]
        c.polyline(pts, color=col, width=0.6)
        c.points(pts, color=col, r=1.8)
        c.label(pts[-1], name, pos="right", size="scriptsize", color=col, gap=5)
