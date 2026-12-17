"""C3, Chapter 1, fig:cond-perturbation. How much a relative change of size eps in A and b changes x, against
kappa_inf(A).

For kappa_2 = 10^0, ..., 10^7 the program builds a matrix A = Q1 diag(s) Q2^T of order 8 with random orthogonal Q1,
Q2 (numpy seed 7) and singular values from 1 to 1/kappa_2 in geometric steps, and a random b. For eps = 10^-8 it
draws 20 random pairs (dA, db) scaled to ||dA||_inf = eps ||A||_inf and ||db||_inf = eps ||b||_inf, solves the
perturbed system, and plots the ratio ||dx||_inf / (eps ||x||_inf). It also plots the pair of the proof of
thm:cond-perturbation, which reaches the bound. The program checks that every random ratio lies below the bound
kappa (1 + ||b|| / (||A|| ||x||)) / (1 - eps kappa) and that the worst pair reaches it to 10^-5."""

import math

import numpy as np

from _c3 import logaxes
from mhb.figlib import WIDE, figure

N, EPS = 8, 1e-8
rng = np.random.default_rng(7)
RAND, WORST = [], []


def ninf(M):
    return float(np.abs(M).sum(axis=1).max()) if M.ndim == 2 else float(np.abs(M).max())


for e in range(8):
    Q1, _ = np.linalg.qr(rng.standard_normal((N, N)))
    Q2, _ = np.linalg.qr(rng.standard_normal((N, N)))
    A = (Q1 * 10.0 ** (-e * np.arange(N) / (N - 1))) @ Q2.T
    Ai = np.linalg.inv(A)
    kap = ninf(A) * ninf(Ai)
    assert EPS * kap < 0.5
    b = rng.standard_normal(N)
    x = np.linalg.solve(A, b)
    bound = kap * (1 + ninf(b) / (ninf(A) * ninf(x))) / (1 - EPS * kap)
    for _ in range(20):
        dA = rng.standard_normal((N, N))
        dA *= EPS * ninf(A) / ninf(dA)
        db = rng.standard_normal(N)
        db *= EPS * ninf(b) / ninf(db)
        r = ninf(np.linalg.solve(A + dA, b + db) - x) / (EPS * ninf(x))
        assert r <= bound, (e, r, bound)
        RAND.append((kap, r))
    # The worst pair: w = sign of the largest row of A^-1, x = A^-1 w, b = w, dA = -eps ||A|| w y^T, db = eps w.
    k = int(np.argmax(np.abs(Ai).sum(axis=1)))
    w = np.sign(Ai[k])
    xw = Ai @ w
    y = np.zeros(N)
    j = int(np.argmax(np.abs(xw)))
    y[j] = np.sign(xw[j])
    dA = -EPS * ninf(A) * np.outer(w, y)
    r = ninf(np.linalg.solve(A + dA, w + EPS * w) - xw) / (EPS * ninf(xw))
    bw = kap * (1 + 1 / (ninf(A) * ninf(xw))) / (1 - EPS * kap)
    assert abs(r / bw - 1) < 1e-5, (e, r, bw)
    WORST.append((kap, r))

ALT = ("A plot on scales of powers of ten of the ratio of the relative change in x to eps against kappa from 1 to "
       "about 10^8. A dashed line marks 2 kappa, the largest value the bound can take, and a solid line marks kappa. "
       "The worst pairs (accent dots) lie on the solid line, where the bound for their right side is kappa + 1. "
       "The random pairs (grey circles) lie below it, most of them by a factor between 3 and 100.")


@figure("c3-cond-perturbation", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def perturbation(c):
    logaxes(c, 0, 9, -1, 10, xlabel=r"\kappa_\infty(A)", ylabel=r"\|\Delta x\|_\infty / (\varepsilon \|x\|_\infty)",
            yticks=[0, 3, 6, 9], xticks=[0, 3, 6, 9])
    c.curve([(0, math.log10(2)), (9, 9 + math.log10(2))], color="ink", width=0.6, dash="dashed")
    c.label((7.6, 7.6 + math.log10(2)), r"2\kappa", pos="above left", size="footnotesize", gap=3)
    c.curve([(0, 0), (9, 9)], color="ink", width=0.7)
    c.label((8.4, 8.4), r"\kappa", pos="below right", size="footnotesize", gap=3)
    for kap, r in RAND:
        c.point((math.log10(kap), math.log10(r)), r=1.3, color="muted", hollow=True)
    for kap, r in WORST:
        c.point((math.log10(kap), math.log10(r)), r=1.6, color="accent")
