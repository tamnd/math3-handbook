"""C4, Chapter 3, fig:kkt-markowitz. The portfolios of least risk for three assets, with and without w >= 0.

The mean returns are mu = (0.06, 0.10, 0.14) and the covariance matrix Sigma has the rows (0.04, 0.006, 0),
(0.006, 0.09, 0.018) and (0, 0.018, 0.16). Without signs, sigma^2(r) = (A r^2 - 2 B r + C)/D. With w >= 0 the
program solves the problem for each r by enumerating the supports, as an active-set method would visit them. It
checks A, B, C and D, the crossings r = 0.0661 and r = 0.1223 where w_3 and w_1 change sign, that the two frontiers
agree between the crossings, and that the long-only frontier lies strictly to the right outside them."""

import itertools

import numpy as np

from mhb.figlib import WIDE, figure

MU = np.array([0.06, 0.10, 0.14])
SIGMA = np.array([[0.04, 0.006, 0.0], [0.006, 0.09, 0.018], [0.0, 0.018, 0.16]])
ONE = np.ones(3)
SI = np.linalg.inv(SIGMA)
A, B, C = ONE @ SI @ ONE, ONE @ SI @ MU, MU @ SI @ MU
D = A * C - B * B
assert abs(A - 37.50) < 0.005 and abs(B - 3.012) < 0.0005 and abs(C - 0.2775) < 0.00005 and abs(D - 1.332) < 0.0005


def weights(r):
    alpha, beta = (A * r - B) / D, (C - B * r) / D
    return SI @ (alpha * MU + beta * ONE)


def sigma(r):
    return np.sqrt((A * r * r - 2 * B * r + C) / D)


def long_only(r):
    """The least risk with w >= 0, mu.w = r and 1.w = 1, by enumerating the supports."""
    best = None
    for k in (1, 2, 3):
        for s in itertools.combinations(range(3), k):
            s = list(s)
            m = np.zeros((k + 2, k + 2))
            m[:k, :k] = 2 * SIGMA[np.ix_(s, s)]
            m[:k, k], m[:k, k + 1] = MU[s], 1.0
            m[k, :k], m[k + 1, :k] = MU[s], 1.0
            rhs = np.zeros(k + 2)
            rhs[k], rhs[k + 1] = r, 1.0
            if abs(np.linalg.det(m)) < 1e-14:
                if k == 1 and abs(MU[s[0]] - r) < 1e-12:
                    v = np.sqrt(SIGMA[s[0], s[0]])
                    best = v if best is None else min(best, v)
                continue
            w = np.linalg.solve(m, rhs)[:k]
            if np.all(w >= -1e-12):
                v = np.sqrt(w @ SIGMA[np.ix_(s, s)] @ w)
                best = v if best is None else min(best, v)
    return best


CROSS = []
for i in range(3):                              # w_i(r) is affine in r; find its zero
    w0, w1 = weights(0.0)[i], weights(1.0)[i]
    CROSS.append(-w0 / (w1 - w0))
assert abs(CROSS[2] - 0.0661) < 0.00005 and abs(CROSS[0] - 0.1223) < 0.00005
LO, HI = CROSS[2], CROSS[0]
assert np.all(weights(0.10) > 0) and weights(0.06)[2] < 0 and weights(0.13)[0] < 0
for r in np.linspace(LO + 1e-4, HI - 1e-4, 50):
    assert abs(long_only(r) - sigma(r)) < 1e-10
for r in list(np.linspace(0.0601, LO - 1e-3, 20)) + list(np.linspace(HI + 1e-3, 0.1399, 20)):
    assert long_only(r) > sigma(r) + 1e-6
assert abs(long_only(0.06) - 0.2) < 1e-9 and abs(long_only(0.14) - 0.4) < 1e-9
assert abs(long_only(0.065) - 0.1826) < 0.00005 and abs(long_only(0.07) - 0.1723) < 0.00005
R0, R1 = 0.03, 0.16
HYP = [(sigma(r), r) for r in np.linspace(R0, R1, 200)]
FRONT = [(long_only(r), r) for r in np.linspace(0.06, 0.14, 241)]
S0, S1 = 0.1, 0.45

ALT = ("Axes risk sigma from 0.1 to 0.45 and return r from 0.03 to 0.16. A thin curve opens to the right, the right "
       "branch of a hyperbola with its tip near sigma 0.16 and r 0.08. A thick curve runs from asset 1 at (0.2, "
       "0.06) to asset 3 at (0.4, 0.14). Between two dashed horizontal lines, at r 0.0661 and 0.1223, it lies on the "
       "thin curve; outside them it bends to the right of it. Asset 2 sits at (0.3, 0.10).")


@figure("c4-kkt-markowitz", size=(WIDE, 2.9), aspect="auto", alt=ALT)
def markowitz(c):
    c.view(S0 - 0.02, S1 + 0.08, R0 - 0.012, R1 + 0.012)
    c.axes(S0, S1, R0, R1, xlabel="\\sigma", ylabel="r", xticks=[0.2, 0.3, 0.4], yticks=[0.06, 0.1, 0.14],
           origin=(S0, R0), over=0.012)
    for r in (LO, HI):
        c.segment((S0, r), (S1, r), color="muted", width=0.4, dash="dashed")
    c.curve(HYP, color="muted", width=0.6)
    c.curve(FRONT, color="accent", width=1.4)
    for i in range(3):
        c.point((np.sqrt(SIGMA[i, i]), MU[i]), label=str(i + 1), pos="below left" if i == 0 else "below right")
    c.label((S1, LO), "0.0661", pos="right", size="footnotesize")
    c.label((S1, HI), "0.1223", pos="right", size="footnotesize")
