"""C24, Chapter 6, fig:lqrg-newton. The errors of Kleinman's iteration (Section 6.6).

Dots: the broom on the cart of eq:stbz-cart with lambda^2 = 9.81, Q = diag(1, 0, 1, 0) and R = 1, from the gain of
ex:stbz-cart-gains for the roots -1, -1, -2, -2. Circles: x' = x + u with q = 3 and r = 1 from k_0 = -2. Each step
solves the Lyapunov equation F^T P + P F + Q + K^T R K = 0 with F = A + BK (as a Kronecker system) and puts
K = -R^(-1) B^T P. The program computes the stabilizing solution P from the stable subspace of the Hamiltonian matrix,
checks it against the gain printed in ex:lqrg-broom, and checks the errors printed in the text.
"""

import numpy as np

from mhb.figlib import WIDE, figure

L2 = 9.81
A = np.array([[0, 1, 0, 0], [0, 0, 0, 0], [0, 0, 0, 1], [0, 0, L2, 0]], dtype=float)
B = np.array([[0], [1], [0], [-1]], dtype=float)
Q = np.diag([1.0, 0, 1, 0])
R = np.eye(1)


def lyap(F, W):
    """The solution X of F^T X + X F + W = 0."""
    n = len(F)
    M = np.kron(np.eye(n), F.T) + np.kron(F.T, np.eye(n))
    X = np.linalg.solve(M, -W.reshape(-1, order="F")).reshape((n, n), order="F")
    return (X + X.T) / 2


def care(A, B, Q, R):
    n = len(A)
    G = B @ np.linalg.solve(R, B.T)
    H = np.block([[A, -G], [-Q, -A.T]])
    w, V = np.linalg.eig(H)
    Z = V[:, w.real < 0]
    assert Z.shape[1] == n
    X = np.real(Z[n:] @ np.linalg.inv(Z[:n]))
    return (X + X.T) / 2


def kleinman(A, B, Q, R, K, steps):
    P = care(A, B, Q, R)
    errs = []
    for _ in range(steps):
        F = A + B @ K
        assert np.linalg.eigvals(F).real.max() < 0
        Pi = lyap(F, Q + K.T @ R @ K)
        errs.append(np.linalg.norm(Pi - P))
        K = -np.linalg.solve(R, B.T @ Pi)
    return P, np.array(errs)


def gains(c1, c2, c3, c4):
    k1, k2 = c4 / L2, c3 / L2
    return np.array([[k1, k2, c2 + k1 + L2, c1 + k2]])


K0 = gains(6, 13, 12, 4)
assert np.allclose(K0, [[0.4077, 1.2232, 23.2177, 7.2232]], atol=1e-4)
P, BROOM = kleinman(A, B, Q, R, K0, 7)
assert np.abs(A.T @ P + P @ A - P @ B @ B.T @ P + Q).max() < 1e-8
assert np.allclose(-B.T @ P, [[1, 2.054627, 30.516418, 9.737910]], atol=1e-6)
assert np.allclose(BROOM[:4], [22.50, 3.362, 0.1165, 1.398e-4], rtol=2e-3)
assert 1.5e-10 < BROOM[4] < 2.5e-10 and BROOM[5:].max() < 1e-9
SCALAR = kleinman(np.array([[1.0]]), np.array([[1.0]]), np.array([[3.0]]), np.eye(1), np.array([[-2.0]]), 4)[1]
assert np.allclose(SCALAR, [0.5, 0.05, 6.0976e-4, 9.29e-8], rtol=2e-3)
assert abs(SCALAR[2] - (3.000609756 - 3)) < 1e-9

ALT = ("The error of Kleinman's iteration against the step i from 0 to 6, with a logarithmic scale from 10^-13 to "
       "10^2. The dots of the broom start at 22.5 and fall to 3.4, 0.12, 1.4 times 10^-4 and 2 times 10^-10, then "
       "stay near 1.5 times 10^-12. The circles of the scalar example fall from 0.5 to 0.05, 6.1 times 10^-4 "
       "and 9.3 times 10^-8. Each fall is about twice as deep as the one before.")


@figure("c24-lqrg-newton", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def newton(c):
    c.view(-0.9, 7.0, -14.2, 2.9)
    c.axes(0, 6.4, -13, 2, xlabel="i", ylabel="", xticks=[1, 2, 3, 4, 5, 6], yticks=[-12, -9, -6, -3, 0],
           yticklabels=["10^{-12}", "10^{-9}", "10^{-6}", "10^{-3}", "1"], origin=(0, -13), zero="", over=0.3)
    pts = [(i, np.log10(e)) for i, e in enumerate(BROOM)]
    c.curve(pts, color="muted", width=0.5)
    for p in pts:
        c.point(p, r=1.9)
    circ = [(i, np.log10(e)) for i, e in enumerate(SCALAR)]
    c.curve(circ, color="accent", width=0.5, dash="dashed")
    for p in circ:
        c.point(p, color="accent", hollow=True, r=2.2)
    c.text((2.5, 0.5), "broom", pos="center")
    c.text((1.1, -4.6), "one state", pos="center", color="accent")
