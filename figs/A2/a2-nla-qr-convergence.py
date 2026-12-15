"""A2, Chapter 14, fig:nla-qr-convergence. The last subdiagonal entry under three choices of the shift.

The matrix is the Hessenberg matrix H_0 of fig:nla-opening, with the eigenvalues 32, 16, 8, 4, 2, 1. The program runs
QR steps H - sI = QR, H <- RQ + sI with the shift s = 0, with the Rayleigh shift s = h_nn, and with the Wilkinson shift
(the eigenvalue of the trailing 2 by 2 block nearer to h_nn), and plots log10 |h_65| against the step k. With s = 0
the entry falls by the factor lambda_6 / lambda_5 = 1/2 per step. With either shift the number of correct digits
about doubles at each step, and the entry falls below 10^-15 within six steps.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

N = 6
LAM = np.array([32, 16, 8, 4, 2, 1.0])
K = 30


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


def wilkinson(h):
    a, b, c, d = h[-2, -2], h[-2, -1], h[-1, -2], h[-1, -1]
    t = (a - d) / 2
    disc = t * t + b * c
    if disc < 0:
        return d
    return d - b * c / (t + math.copysign(math.sqrt(disc), t)) if t + math.copysign(math.sqrt(disc), t) != 0 else d


def run(shift):
    h = H0.copy()
    out = [abs(h[-1, -2])]
    for _ in range(K):
        s = shift(h)
        q, r = np.linalg.qr(h - s * np.eye(N))
        h = r @ q + s * np.eye(N)
        out.append(abs(h[-1, -2]))
        if out[-1] < 1e-17:
            break
    return [math.log10(max(x, 1e-17)) for x in out]


X = np.random.default_rng(14).standard_normal((N, N))
H0 = hessenberg(X @ np.diag(LAM) @ np.linalg.inv(X))
NONE = run(lambda h: 0.0)
RAY = run(lambda h: h[-1, -1])
WIL = run(wilkinson)
assert all(-0.45 < b - a < -0.15 for a, b in zip(NONE[10:], NONE[11:]))      # factor near 1/2 per step
assert min(i for i, y in enumerate(RAY) if y < -15) <= 6
assert min(i for i, y in enumerate(WIL) if y < -15) <= 6

ALT = ("A plot with the step k from 0 to 30 across and log10 of the last subdiagonal entry up, from 0 down to -16. "
       "The points for no shift fall along a straight line by about 0.3 per step and reach about -9 at k = 30. The "
       "points for the Rayleigh shift and the Wilkinson shift fall faster and faster and pass -15 within six steps.")


@figure("a2-nla-qr-convergence", size=(FULL, 2.2), aspect="auto", alt=ALT)
def qr_convergence(c):
    c.axes(0, 31, -17, 1, xlabel="k", ylabel="", xticks=[5, 10, 15, 20, 25, 30], yticks=[-16, -12, -8, -4, 0],
           yticklabels=["10^{-16}", "10^{-12}", "10^{-8}", "10^{-4}", "1"], origin=(0, -17), zero="", grid=True,
           over=0.4)
    for data, col, hollow in [(NONE, "ink", True), (RAY, "accent", False), (WIL, "muted", False)]:
        pts = list(enumerate(data))
        c.polyline(pts, color=col, width=style.CONSTR)
        for p in pts:
            c.point(p, color=col, hollow=hollow, r=1.4)
    c.text((22, NONE[22]), "no shift", pos="above right", size="footnotesize")
    c.text((3.2, -5.5), r"$s = h_{nn}$", pos="right", size="footnotesize", color="accent")
    c.text((5.2, -12), "Wilkinson shift", pos="right", size="footnotesize", color="muted")
