"""A2, Chapter 14, fig:nla-cg-convergence. Conjugate gradients for two condition numbers, with the Chebyshev bound.

For kappa = 10 and kappa = 1000 the matrix is diagonal of order 300 with eigenvalues evenly spread over [1, kappa], and
the exact solution has all entries 1. The program runs conjugate gradients from x_0 = 0 and plots log10 of
|e_k|_A / |e_0|_A against k (dots), with the bound 2 ((sqrt(kappa) - 1) / (sqrt(kappa) + 1))^k of Section 14.4
(dashed). It checks that every dot lies below its bound, and that kappa = 10 reaches 10^-10 in fewer than 40 steps. For kappa = 1000 the
dots bend down below their line after step 40: the bound uses only the ends of the spectrum.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

N = 300
K = 80


def run(kappa):
    d = np.linspace(1, kappa, N)
    xs = np.ones(N)
    b = d * xs
    x, r = np.zeros(N), b.copy()
    p, rr = r.copy(), r @ r
    e0 = math.sqrt(xs @ (d * xs))
    out = [0.0]
    for _ in range(K):
        ap = d * p
        al = rr / (p @ ap)
        x += al * p
        r -= al * ap
        rn = r @ r
        p = r + rn / rr * p
        rr = rn
        e = x - xs
        out.append(math.log10(math.sqrt(e @ (d * e)) / e0))
        if out[-1] < -12:
            break
    return out


def bound(kappa, k):
    s = math.sqrt(kappa)
    return math.log10(2) + k * math.log10((s - 1) / (s + 1))


DATA = {kappa: run(kappa) for kappa in (10, 1000)}
for kappa, ys in DATA.items():
    assert all(y <= bound(kappa, k) + 1e-9 for k, y in enumerate(ys))
assert min(k for k, y in enumerate(DATA[10]) if y < -10) < 40
assert -6 < DATA[1000][-1] < -4 and DATA[1000][-1] < bound(1000, 80) - 3

ALT = ("A plot with the step k from 0 to 80 across and the relative error in the A-norm up, from 1 down to 10^-12. "
       "For kappa = 10 the dots fall steeply and pass 10^-10 before step 40, just under a dashed straight line, the "
       "bound. For kappa = 1000 the dots fall slowly, under a second dashed line that is much flatter, and reach about "
       "10^-5 at step 80, well below their line in the second half.")


@figure("a2-nla-cg-convergence", size=(FULL, 2.2), aspect="auto", alt=ALT)
def cg_convergence(c):
    c.axes(0, 82, -12.5, 0.8, xlabel="k", ylabel="", xticks=[20, 40, 60, 80], yticks=[-12, -8, -4, 0],
           yticklabels=["10^{-12}", "10^{-8}", "10^{-4}", "1"], origin=(0, -12.5), zero="", grid=True, over=0.4)
    for kappa, col in [(10, "accent"), (1000, "ink")]:
        ys = DATA[kappa]
        kmax = 82 if kappa == 1000 else 44
        c.segment((0, bound(kappa, 0)), (kmax, bound(kappa, kmax)), color=col, width=style.CONSTR, dash="dashed")
        for k, y in enumerate(ys):
            c.point((k, y), color=col, r=1.1)
    c.text((24, -4.6), r"$\kappa = 10$", pos="right", size="footnotesize", color="accent")
    c.text((60, DATA[1000][60]), r"$\kappa = 1000$", pos="below", size="footnotesize")
