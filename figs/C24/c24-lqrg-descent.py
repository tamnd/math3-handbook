"""C24, Chapter 6, fig:lqrg-descent. Gradient descent on the gain of a scalar discrete system (Section 6.9).

The system is x_{k+1} = 2 x_k + u_k with q = r = sigma_0 = 1 and the law u = k x. For |2 + k| < 1 the price is
C(k) = (1 + k^2) / (1 - (2 + k)^2). The least price is C* = 2 + sqrt 5, the solution of p^2 - 4p - 1 = 0, at
k* = -2p / (1 + p). The program checks the printed numbers of ex:lqrg-descent-scalar, the gradient 2 E_k Sigma_k of
thm:lqrg-gradient against the derivative of C, and runs k_{j+1} = k_j - eta C'(k_j) from k_0 = -2.5.
"""

import numpy as np

from mhb.figlib import WIDE, figure


def price(k):
    m = 2 + k
    return (1 + k * k) / (1 - m * m)


def grad(k):
    m = 2 + k
    return (2 * k * (1 - m * m) + 2 * m * (1 + k * k)) / (1 - m * m) ** 2


def grad_thm(k):
    m = 2 + k
    p = (1 + k * k) / (1 - m * m)          # P_k
    sig = 1 / (1 - m * m)                  # Sigma_k
    e = (1 + p) * k + 2 * p                # E_k = (r + b^2 p) k + b p a
    return 2 * e * sig


PSTAR = 2 + np.sqrt(5)
KSTAR = -2 * PSTAR / (1 + PSTAR)
assert abs(PSTAR ** 2 - 4 * PSTAR - 1) < 1e-12 and abs(price(KSTAR) - PSTAR) < 1e-12
for k in (-2.5, -2.0, -1.7, -1.2):
    assert abs(grad(k) - grad_thm(k)) < 1e-9
    h = 1e-6
    assert abs(grad(k) - (price(k + h) - price(k - h)) / (2 * h)) < 1e-5
assert abs(price(-2.5) - 29 / 3) < 1e-12 and abs(grad(-2.5) + 19.5556) < 1e-4
# the partial fractions: with m = 2 + k, C = -1 + 1/(1 - m) + 5/(1 + m)
for k in (-2.7, -2.0, -1.3):
    m = 2 + k
    assert abs(price(k) - (-1 + 1 / (1 - m) + 5 / (1 + m))) < 1e-12


def run(eta, steps):
    k, errs = -2.5, []
    for _ in range(steps + 1):
        assert abs(2 + k) < 1
        errs.append(price(k) - PSTAR)
        k = k - eta * grad(k)
    return np.array(errs)


E05 = run(0.05, 11)
assert np.allclose(E05[:6], [5.431, 0.06228, 0.004566, 5.917e-4, 8.438e-5, 1.241e-5], rtol=1e-3)
assert abs(E05[11] / 1.383e-10 - 1) < 2e-3
assert abs(-2.5 - 0.1 * grad(-2.5) - (-0.544)) < 1e-3 and abs(2 + (-2.5 - 0.1 * grad(-2.5))) > 1
E01 = run(0.01, 30)
E02 = run(0.02, 30)
assert abs(E01[11] - 0.2409) < 1e-4 and abs(E02[1] - 1.277) < 1e-3
SERIES = {0.01: E01, 0.02: E02, 0.05: E05}
LABY = {eta: float(np.log10(SERIES[eta][27])) + 0.3 for eta in (0.01, 0.02)}
STYLE = {0.01: ("ink", "dashed", True), 0.02: ("ink", "solid", True), 0.05: ("accent", "solid", False)}

ALT = ("The error C(k_j) - C* against the step j from 0 to 30, with a logarithmic scale from 10^-11 to 10. All three "
       "series start at 5.4. For eta = 0.05 the error falls to 0.06 at the first step and then along a steep straight "
       "line to about 10^-10 at step 11. For eta = 0.02 and eta = 0.01 the lines are straight but less steep; at step "
       "30 they reach about 3 times 10^-7 and 3 times 10^-3.")


@figure("c24-lqrg-descent", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def descent(c):
    c.view(-3.5, 32.5, -11.9, 2.2)
    c.axes(0, 30, -11, 1, xlabel="j", ylabel="", xticks=[5, 10, 15, 20, 25, 30], yticks=[-10, -8, -6, -4, -2, 0],
           yticklabels=["10^{-10}", "10^{-8}", "10^{-6}", "10^{-4}", "10^{-2}", "1"], origin=(0, -11), zero="",
           over=1.0)
    for eta, errs in SERIES.items():
        col, dash, hollow = STYLE[eta]
        pts = [(j, np.log10(e)) for j, e in enumerate(errs)]
        c.curve(pts, color=col, width=0.8, dash=dash)
        for p in pts:
            c.point(p, color=col, hollow=hollow, r=1.3)
    c.label((13.0, -9.8), r"\eta = 0.05", pos="right", color="accent")
    c.label((27.0, LABY[0.02]), r"\eta = 0.02", pos="above")
    c.label((27.0, LABY[0.01]), r"\eta = 0.01", pos="above")
