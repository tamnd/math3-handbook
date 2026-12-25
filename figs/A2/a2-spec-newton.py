"""A2, Chapter 9, fig:spec-newton. The Newton iteration for the unitary factor of the polar decomposition.

X_0 = T and X_{k+1} = (X_k + X_k^{-*})/2. The vertical axis is log10 of the error |X_k - U|_F, where U is the unitary
factor from the singular value decomposition T = W Sigma V^* as U = W V^*. Three matrices: the shear [[1, 2], [0, 1]]
of Section 9.7 (coloured), a random 6 by 6 complex matrix (seed 1, black), and a 6 by 6 matrix with condition
number 10^4 (seed 1, singular values from 1 to 10^-4, grey). The errors fall slowly while the iteration halves the
large singular values and doubles the small ones, then the number of correct digits about doubles at each step. The
method: the program runs the iteration until the error is below 1e-14 or a step no longer halves it (rounding
error), and checks that each run ends in at most 20 steps below 1e-11, and that once the error is below 1e-3 the
next step raises the number of correct digits by at least a factor 1.7.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

rng = np.random.default_rng(1)
n = 6
G = rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))
Wq, _ = np.linalg.qr(rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n)))
Vq, _ = np.linalg.qr(rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n)))
H = Wq @ np.diag(np.logspace(0, -4, n)) @ Vq.conj().T
mats = [np.array([[1.0, 2.0], [0.0, 1.0]], dtype=complex), G, H]


def errors(T):
    W, s, Vh = np.linalg.svd(T)
    U = W @ Vh
    X, out = T, [np.linalg.norm(T - U)]
    while out[-1] > 1e-14:
        X = (X + np.linalg.inv(X).conj().T) / 2
        out.append(np.linalg.norm(X - U))
        if out[-1] < 1e-8 and out[-1] > out[-2] / 2:   # rounding error: no more progress
            out.pop()
            break
        assert len(out) <= 20
    return np.log10(np.maximum(out, 1e-16))


runs = [errors(T) for T in mats]
for e in runs:
    k = int(np.argmax(e < -3))     # the first step with error below 1e-3, in the quadratic phase
    assert e[k + 1] < 1.7 * e[k] and e[-1] < -11
STYLE = [("accent", "solid", "shear"), ("ink", "dashed", "random"), ("muted", "solid", r"$\kappa = 10^4$")]

ALT = ("A plot of the logarithm of the error against the step, from 0 to 20 steps. Three broken lines start near 1. "
       "The lines for a shear and for a random matrix fall faster and faster to about 10 to the minus 15 at steps 6 "
       "and 7. The line for a matrix with condition number 10 to the 4 first jumps up, falls slowly until about step "
       "14, and then drops to about 10 to the minus 12 at step 18.")


@figure("a2-spec-newton", size=(FULL, 2.4), aspect="auto", alt=ALT)
def newton(cv):
    cv.axes(0, 20.5, -16.7, 4.2, xlabel="k", ylabel="", xticks=[0, 5, 10, 15, 20], yticks=[-15, -10, -5, 0],
            yticklabels=["$10^{-15}$", "$10^{-10}$", "$10^{-5}$", "$1$"], origin=(0, -16.7), zero="",
            over=0.6)
    for e, (color, dash, name) in zip(runs, STYLE):
        pts = list(zip(range(len(e)), e))
        cv.path(pts, color=color, width=style.VECTOR, dash=dash)
        for p in pts:
            cv.point(p, color=color, r=1.3)
        cv.text(pts[-1], name, pos="right", size="footnotesize", color=color)
