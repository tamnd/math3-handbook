"""A2, Chapter 14, fig:nla-opening. The subdiagonal of a Hessenberg matrix shrinks under QR steps.

A random 6 by 6 matrix with the eigenvalues 32, 16, 8, 4, 2, 1 is reduced to upper Hessenberg form H_0 by Householder
reflections, and then H_{k+1} = R_k Q_k, where H_k = Q_k R_k, with no shift. Each panel shades the entry (i, j) of
H_k by log10 |h_ij|: dark for large entries, light for small ones, white for the zeros below the subdiagonal. The
program checks that each H_k is Hessenberg, that the entry (i + 1, i) shrinks by about the ratio lambda_{i+1} /
lambda_i = 1/2 per step, and that the diagonal of H_16 holds the eigenvalues to three digits.
"""

import numpy as np

from mhb.figlib import FULL, figure, style, tint

N = 6
LAM = np.array([32, 16, 8, 4, 2, 1.0])
STEPS = [0, 4, 8, 16]


def hessenberg(a):
    h = a.copy()
    for k in range(N - 2):
        x = h[k + 1:, k].copy()
        v = x.copy()
        v[0] += np.copysign(np.linalg.norm(x), x[0])
        v /= np.linalg.norm(v)
        h[k + 1:, :] -= 2 * np.outer(v, v @ h[k + 1:, :])
        h[:, k + 1:] -= 2 * np.outer(h[:, k + 1:] @ v, v)
        h[k + 2:, k] = 0
    return h


X = np.random.default_rng(14).standard_normal((N, N))
A = X @ np.diag(LAM) @ np.linalg.inv(X)
H = [hessenberg(A)]
for _ in range(STEPS[-1]):
    q, r = np.linalg.qr(H[-1])
    H.append(r @ q)
for h in H:
    assert np.allclose(np.tril(h, -2), 0, atol=1e-12)
SUB = [np.abs(np.diag(H[k], -1)) for k in STEPS]
assert np.all(SUB[3] < SUB[2] / 50) and np.all(SUB[2] < SUB[1] / 5) and np.max(SUB[3]) < 1e-3
assert np.allclose(np.diag(H[16]), LAM, atol=5e-3)
assert np.isclose(np.trace(H[16]), LAM.sum())

ALT = ("Four 6 by 6 grids of shaded squares in a row, marked k = 0, 4, 8 and 16. In each grid the squares below the "
       "subdiagonal are white. In the first grid the subdiagonal squares are dark. From grid to grid the subdiagonal "
       "squares grow lighter, and in the last grid they are almost white, while the diagonal and the squares above it "
       "stay dark.")


def shade(x):
    """The tint of an entry of size x: 0 (full colour) at 10^2, 0.96 at 10^-5 and below."""
    t = (2 - np.log10(max(x, 1e-300))) / 7
    return float(np.clip(t, 0.0, 1.0)) * 0.96


@figure("a2-nla-opening", size=(FULL, 1.65), panels=4, alt=ALT)
def opening(*cs):
    for c, k in zip(cs, STEPS, strict=True):
        h = H[k]
        for i in range(N):
            for j in range(N):
                sq = [(j, -i), (j + 1, -i), (j + 1, -i - 1), (j, -i - 1)]
                if i > j + 1:
                    c.polygon(sq, fill="white", color="light", width=style.AXIS)
                else:
                    c.polygon(sq, fill=tint("accent", shade(abs(h[i, j]))), color="white", width=style.AXIS)
        for i in range(N - 1):          # mark the subdiagonal
            c.polygon([(i, -i - 1), (i + 1, -i - 1), (i + 1, -i - 2), (i, -i - 2)], color="ink",
                      width=style.CTRL)
        c.caption = f"$k = {k}$"
