"""A9, Chapter 6, fig:rtsp-so5. The roots of so_5 in the plane, with eps_1 and eps_2 as unit vectors.

The program builds the matrices x with x^T S + S x = 0 for the symmetric form of so_5 and reads the weights of
diag(h_1, h_2, -h_1, -h_2, 0) from their nonzero places. It checks the number 8 and the lengths. Each label has the
root and a root vector, with 1' = 3, 2' = 4 and o = 5.
"""

import math

from mhb.figlib import FULL, figure

M, SIGN = 5, 1
W = [(1, 0), (0, 1), (-1, 0), (0, -1), (0, 0)]                 # the weights of the basis vectors
S = [[0] * M for _ in range(M)]
for k in range(2):
    S[k][k + 2], S[k + 2][k] = 1, SIGN
S[4][4] = 1


def in_algebra(x):
    """Test x^T S + S x = 0 for x given as a dictionary of its nonzero places."""
    t = [[0] * M for _ in range(M)]
    for (i, j), v in x.items():
        for k in range(M):
            t[j][k] += v * S[i][k]
            t[k][j] += S[k][i] * v
    return all(v == 0 for row in t for v in row)


ROOTS = {}                                             # root -> the nonzero places of a root vector
places = [(i, j) for i in range(M) for j in range(M) if W[i] != W[j]]
for p in places:
    for q in places:
        for s in (1, -1):
            x = {p: 1} if p == q else {p: 1, q: s}
            wp, wq = [tuple(a - b for a, b in zip(W[i], W[j])) for i, j in (p, q)]
            if wp == wq and in_algebra(x):
                ROOTS.setdefault(wp, x)
assert len(ROOTS) == 8
assert sorted({a * a + b * b for a, b in ROOTS}) == [1, 2]
assert all((-a, -b) in ROOTS for a, b in ROOTS)


def name(r):
    out = ""
    for m, e in zip(r, (r"\varepsilon_1", r"\varepsilon_2")):
        if m:
            out += ("-" if m < 0 else ("+" if out else "")) + (str(abs(m)) if abs(m) > 1 else "") + e
    return out


def vector(r):
    """The root vector as a sum of matrix units, with the order and the signs of the table in Section 6.9."""
    index = ["1", "2", "1'", "2'", "o"]
    x = sorted(ROOTS[r].items(), reverse=r[0] < 0 and r[1] < 0)
    out = ""
    for (i, j), v in x:
        v *= x[0][1]
        out += ("-" if v < 0 else ("+" if out else "")) + "E_{%s%s}" % (index[i], index[j])
    return out


ALT = ("Eight arrows from one point. Four short arrows point along the axes to eps_1, eps_2 and their negatives. Four "
       "longer arrows point along the diagonals to the vectors with coordinates 1 or -1. "
       "Under each root stands its root vector, a sum or a difference of matrix units.")


@figure("a9-rtsp-so5", size=(FULL, 2.9), alt=ALT)
def so5(c):
    for r in sorted(ROOTS):
        color = "accent" if r[0] * r[0] + r[1] * r[1] == 1 else "ink"
        c.arrow((0, 0), r, color=color, width=1.0)
        text = r"\begin{gathered}%s\\ %s\end{gathered}" % (name(r), vector(r))
        c.label(r, text, pos=math.degrees(math.atan2(r[1], r[0])), size="footnotesize", color=color)
    c.point((0, 0), r=1.8)
