"""N12, Chapter 8, fig:essp-box. The eigenvalues of -d^2/dx^2 - 6 sech^2 x in growing boxes.

The operator on (-L, L) with Dirichlet conditions is replaced by the finite difference matrix of step h = 0.01,
as in alg:essp-box-eigenvalues, and its lowest eigenvalues are found by bisection on the Sturm count (the number of
negative pivots of the LDL^T factorization), vectorized over L and over the index of the eigenvalue. (a) The six
lowest eigenvalues against L in [0.5, 12], cut at 2.5, with -4 and -1 dashed. (b) log10 of |E_j(L) - E_j(20)| for
j = 0, 1 against L, with the slopes e^(-4L) and e^(-2L) dotted (shifted up by a factor 10). The program checks the
Sturm count against numpy for L = 2, the values -4 and -1 at L = 12 to 5e-5, the third eigenvalue at L = 12
against (pi / (2 (L - 3/2)))^2 to 3 percent, and the fitted slopes of (b).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

H = 0.01


def matrices(ls):
    """The diagonals and off-diagonals of the box matrices for the half-widths ls, padded to one length with
    decoupled entries 1e12 that add no eigenvalue below 1e12."""
    ns = [int(round(2 * L / H)) - 1 for L in ls]
    nmax = max(ns)
    diag = np.full((len(ls), nmax), 1e12)
    off = np.zeros((len(ls), nmax))
    for i, (L, n) in enumerate(zip(ls, ns)):
        x = -L + H * np.arange(1, n + 1)
        diag[i, :n] = 2 / H ** 2 - 6 / np.cosh(x) ** 2
        off[i, 1:n] = -1 / H ** 2
    return diag, off


def count(diag, off, lam):
    """For each row i and each column of lam, the number of eigenvalues of matrix i below lam[i, j]."""
    d = diag[:, :1] - lam
    c = (d < 0).astype(int)
    for j in range(1, diag.shape[1]):
        d = np.where(d == 0, 1e-300, d)
        d = diag[:, j:j + 1] - lam - off[:, j:j + 1] ** 2 / d
        c += d < 0
    return c


def lowest(ls, k, steps=56):
    diag, off = matrices(ls)
    lo = np.full((len(ls), k), -6.5)
    hi = np.full((len(ls), k), 60.0)
    idx = np.arange(k)[None, :]
    for _ in range(steps):
        mid = (lo + hi) / 2
        below = count(diag, off, mid) > idx
        hi = np.where(below, mid, hi)
        lo = np.where(below, lo, mid)
    return (lo + hi) / 2


d2, o2 = matrices([2.0])
n2 = int(round(4 / H)) - 1
m2 = np.diag(d2[0, :n2]) + np.diag(o2[0, 1:n2], 1) + np.diag(o2[0, 1:n2], -1)
assert np.allclose(lowest([2.0], 4)[0], np.linalg.eigvalsh(m2)[:4], atol=1e-9)

LA = [round(0.5 + 0.1 * i, 2) for i in range(116)]
EA = lowest(LA, 6)
assert abs(EA[-1, 0] + 4) < 5e-5 and abs(EA[-1, 1] + 1) < 5e-5
assert abs(EA[-1, 2] / (math.pi / (2 * (12 - 1.5))) ** 2 - 1) < 0.03

LB = [round(1 + 0.25 * i, 2) for i in range(29)] + [20.0]
EB = lowest(LB, 2)
DIST = np.abs(EB[:-1] - EB[-1])
LBA = np.array(LB[:-1])
m0 = (LBA >= 2) & (LBA <= 5)
m1 = (LBA >= 3) & (LBA <= 8)
s0 = np.polyfit(LBA[m0], np.log(DIST[m0, 0]), 1)[0]
s1 = np.polyfit(LBA[m1], np.log(DIST[m1, 1]), 1)[0]
assert abs(s0 + 4) < 0.3 and abs(s1 + 2) < 0.2, (s0, s1)
FLOOR = 1e-9
TOPA = 2.5

ALT = ("Two panels. Left: against L from 0.5 to 12, six falling curves of eigenvalues; the lowest two level off "
       "at the dashed lines -4 and -1, the others come down from the top and flatten towards 0. Right: on a log "
       "scale from 1e-9 to 10, the distances of the two lowest eigenvalues from their limits against L from 1 to "
       "8: two straight falling lines, the steeper one for the lowest eigenvalue, each next to a dotted line of "
       "its slope.")


def clipped(xs, ys, top):
    """The pieces of the polyline (xs, ys) below top, with the crossing points of the line y = top."""
    pieces, cur = [], []
    for i in range(len(xs)):
        x, y = float(xs[i]), float(ys[i])
        if y <= top:
            if not cur and i > 0:
                x0, y0 = float(xs[i - 1]), float(ys[i - 1])
                cur.append((x0 + (top - y0) / (y - y0) * (x - x0), top))
            cur.append((x, y))
        elif cur:
            x0, y0 = cur[-1]
            cur.append((x0 + (top - y0) / (y - y0) * (x - x0), top))
            pieces.append(cur)
            cur = []
    if cur:
        pieces.append(cur)
    return pieces


@figure("n12-essp-box", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def box(a, b):
    a.axes(0, 12.8, -4.6, TOPA, xlabel="L", ylabel="E", xticks=[4, 8, 12], yticks=[-4, -1, 1, 2],
           halo=("y-4", "y-1"))
    for e in (-4, -1):
        a.segment((0, e), (12, e), color="muted", width=0.5, dash="dashed")
    for j in range(6):
        for piece in clipped(LA, EA[:, j], TOPA):
            a.curve(piece, color=("series1", "series2")[j] if j < 2 else "series3", width=0.8)
    b.axes(1, 8, -9, 1, xlabel="L", ylabel="", xticks=[2, 4, 6, 8], yticks=[-9, -6, -3, 0],
           yticklabels=["10^{-9}", "10^{-6}", "10^{-3}", "1"], origin=(1, -9))
    for j, col, slope, at in ((0, "series1", 4, 3.0), (1, "series2", 2, 5.0)):
        pts = [(float(L), math.log10(v)) for L, v in zip(LBA, DIST[:, j]) if v > FLOOR]
        b.curve(pts, color=col, width=0.8)
        for p in pts:
            b.point(p, color=col, r=1.0)
        i = LB.index(at)
        c0 = math.log10(DIST[i, j]) + 1 + slope * at * math.log10(math.e)
        line = [(float(L), c0 - slope * L * math.log10(math.e)) for L in np.linspace(1, 8, 50)]
        line = [p for p in line if -9 <= p[1] <= 1]
        b.curve(line, color="muted", width=0.6, dash="dotted")
        b.label(line[len(line) // 2], f"e^{{-{slope}L}}", pos="above right", size="scriptsize", color="muted")
    a.caption = r"$\sigma\big(-\tfrac{d^2}{dx^2} - 6\,\mathrm{sech}^2 x\big)$ on $(-L, L)$"
    b.caption = r"$|E_j(L) - E_j(20)|$, $j = 0, 1$"
