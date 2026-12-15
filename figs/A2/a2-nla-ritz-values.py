"""A2, Chapter 14, fig:nla-ritz-values. Lanczos Ritz values approach the extreme eigenvalues first.

The matrix is diagonal of order 102, with 100 eigenvalues evenly spread in [0, 2] and two outliers 2.5 and 3. The
start vector has all entries 1. For k = 1, ..., 20 the program runs k steps of the Lanczos method with full
reorthogonalization and plots the k eigenvalues of T_k (the Ritz values) above k. The Ritz values at the outliers
converge first: at k = 20 the largest two agree with 3 and 2.5 to ten digits, while the inner Ritz values are still
moving.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

D = np.concatenate([np.linspace(0, 2, 100), [2.5, 3.0]])
N = len(D)
K = 20


def lanczos(k):
    q = np.ones(N) / np.sqrt(N)
    basis = [q]
    alpha, beta = [], []
    prev, b = np.zeros(N), 0.0
    for j in range(k):
        w = D * q - b * prev
        a = w @ q
        w -= a * q
        for u in basis:                       # full reorthogonalization
            w -= (w @ u) * u
        alpha.append(a)
        if j == k - 1:
            break
        b = np.linalg.norm(w)
        beta.append(b)
        prev, q = q, w / b
        basis.append(q)
    return np.diag(alpha) + np.diag(beta, 1) + np.diag(beta, -1)


RITZ = [np.linalg.eigvalsh(lanczos(k)) for k in range(1, K + 1)]
assert abs(RITZ[-1][-1] - 3.0) < 1e-10 and abs(RITZ[-1][-2] - 2.5) < 1e-10
assert all(np.all(r >= -1e-12) and np.all(r <= 3 + 1e-12) for r in RITZ)        # inside [lambda_min, lambda_max]
assert abs(RITZ[-1][-3] - 2.0) > 1e-4                                             # an inner value still moving

ALT = ("A plot with the step k from 1 to 20 across and the value from 0 to 3 up. Above each k stand k dots, the Ritz "
       "values. At the right edge short ticks mark the eigenvalues: a dense band from 0 to 2 and two single ticks at "
       "2.5 and 3. The top dots settle on 3 after about eight steps and the next dots on 2.5 soon after, while the "
       "dots inside the band keep moving.")


@figure("a2-nla-ritz-values", size=(FULL, 2.3), aspect="auto", alt=ALT)
def ritz_values(c):
    c.axes(0, 22.2, -0.15, 3.3, xlabel="k", ylabel="", xticks=[5, 10, 15, 20], yticks=[0, 1, 2, 2.5, 3],
           yticklabels=["0", "1", "2", "2.5", "3"], origin=(0, -0.15), zero="", grid=False, over=0.2)
    for x in D:
        c.segment((21.3, x), (21.9, x), color="muted", width=style.AXIS)
    for k, r in enumerate(RITZ, start=1):
        for x in r:
            c.point((k, x), color="accent", r=1.2)
