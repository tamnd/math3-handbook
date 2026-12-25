"""N12, Chapter 7, fig:krel-convergence. Boxes that grow converge in the strong resolvent sense only.

H_L is the Dirichlet Laplacian of (-L, L) plus -1 outside. (a) sigma(H_L) in [-1.5, 10] for L = 1, 2, 4, 8: the
point -1 and the eigenvalues (k pi / 2L)^2. (b) log10 ||R_L(i) phi - R(i) phi|| for phi = exp(-x^2), with
R(z) = (z - A)^-1, against L. Both resolvents are computed by finite differences of step h = 0.01 and a
tridiagonal solve; R(i) phi is taken on the box [-40, 40]. Outside (-L, L), R_L(i) phi = phi / (i + 1). The
program checks the eigenvalue formula against the finite difference matrix for L = 1, the errors 0.729 at L = 1,
0.0879 at L = 4 and 1.82e-5 at L = 16, and a fitted decay rate near 1/sqrt 2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

H = 0.01


def thomas(off, diag, rhs):
    n = len(rhs)
    cp = np.zeros(n, complex)
    dp = np.zeros(n, complex)
    cp[0], dp[0] = off / diag, rhs[0] / diag
    for i in range(1, n):
        m = diag - off * cp[i - 1]
        cp[i], dp[i] = off / m, (rhs[i] - off * dp[i - 1]) / m
    x = np.zeros(n, complex)
    x[-1] = dp[-1]
    for i in range(n - 2, -1, -1):
        x[i] = dp[i] - cp[i] * x[i + 1]
    return x


def solve(L):
    # (i - A) u = phi with A = -d^2/dx^2, Dirichlet at +-L: i u + u'' = phi
    n = int(round(2 * L / H)) - 1
    x = -L + H * np.arange(1, n + 1)
    return x, thomas(1 / H ** 2, 1j - 2 / H ** 2, np.exp(-x ** 2))


XR, UR = solve(40)


def error(L):
    x, u = solve(L)
    idx = np.round((x + 40) / H).astype(int) - 1
    assert np.allclose(XR[idx], x)
    d = np.exp(-XR ** 2) / (1j + 1) - UR
    d[idx] = u - UR[idx]
    return math.sqrt(np.sum(np.abs(d) ** 2) * H)


LS = [1, 2, 3, 4, 6, 8, 10, 12, 14, 16]
ERR = [error(L) for L in LS]
assert abs(ERR[0] - 0.729) < 5e-4 and abs(ERR[-1] - 1.82e-5) < 5e-8 and abs(ERR[3] - 0.0879) < 5e-5
slope = np.polyfit(LS[3:], np.log(ERR[3:]), 1)[0]
assert abs(slope + 1 / math.sqrt(2)) < 0.03

n = int(round(2 / H)) - 1
D = (2 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1)) / H ** 2
ev = np.linalg.eigvalsh(D)[:2]
assert np.allclose(ev, [(math.pi / 2) ** 2, math.pi ** 2], rtol=1e-4)


def spectrum(L):
    out, k = [-1.0], 1
    while (k * math.pi / (2 * L)) ** 2 <= 10:
        out.append((k * math.pi / (2 * L)) ** 2)
        k += 1
    return out


assert len(spectrum(8)) == 17

ALT = ("Two panels. Left: four rows of dots, for L = 1, 2, 4 and 8, on the axis from -1.5 to 10. Each row has a dot "
       "at -1; the other dots, 2, 4, 8 and 16 of them up to 10, start at about 2.5, 0.6, 0.15 and 0.04 and grow "
       "denser with L. Right: the error on a log scale against L from 1 to 16, falling along a straight line from "
       "about 0.7 to about 2e-5.")


@figure("n12-krel-convergence", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def convergence(a, b):
    a.axes(-1.5, 10, 0.4, 4.6, xlabel="\\lambda", ylabel="L", xticks=[-1, 0, 5, 10], yticks=[1, 2, 3, 4],
           yticklabels=["1", "2", "4", "8"], origin=(-1.5, 0.4))
    for row, L in enumerate((1, 2, 4, 8), start=1):
        a.segment((-1.5, row), (10, row), color="light", width=0.4)
        for lam in spectrum(L):
            a.point((lam, row), color="series2" if lam < 0 else "series1", r=1.3)
    b.axes(0, 16, -5, 0, xlabel="L", ylabel="\\log_{10} \\text{error}", xticks=[4, 8, 12, 16],
           yticks=[-4, -2, 0], origin=(0, -5))
    pts = [(L, math.log10(v)) for L, v in zip(LS, ERR)]
    b.curve(pts, color="series1", width=0.8)
    for p in pts:
        b.point(p, color="series1", r=1.3)
    a.caption = r"$\sigma(H_L)$"
    b.caption = r"$\lVert R_L(i) \varphi - R(i) \varphi \rVert$"
