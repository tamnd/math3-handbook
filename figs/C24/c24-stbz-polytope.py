"""C24, Chapter 4, fig:stbz-polytope. One gain for a cart with a load between 1 kg and 3 kg (Section 4.8).

The cart obeys z'' = beta u with beta = 1/M and M in [1, 3], so beta in [1/3, 1]. The gain is K = (-2, -3), from
P with the rows (1, -1/2), (-1/2, 1) and Y = KP = (-1/2, -2). Panel (a): z(t) from x(0) = (1, 0) for M = 1, 2, 3.
Panel (b): z(t) for a load that jumps between 1 kg and 3 kg every second, with the bound sqrt(3) e^{-rate t},
rate = (7 - sqrt 26)/18, of prop:stbz-polytope and its mirror image. The program checks the matrix inequality at both
ends exactly, integrates with Runge-Kutta steps, checks the constant loads against the matrix exponential, checks
that V = x^T P^{-1} x never increases along the switched solution, and checks that the labels sit off the curves.
"""

from fractions import Fraction as Fr

import numpy as np

from mhb.figlib import FULL, figure

K = (Fr(-2), Fr(-3))
P = [[Fr(1), Fr(-1, 2)], [Fr(-1, 2), Fr(1)]]
Y = (K[0] * P[0][0] + K[1] * P[1][0], K[0] * P[0][1] + K[1] * P[1][1])
assert Y == (Fr(-1, 2), Fr(-2))


def lmi(beta):
    """A P + P A^T + B Y + Y^T B^T for A = [[0, 1], [0, 0]] and B = (0, beta)."""
    return [[Fr(-1), 1 - beta / 2], [1 - beta / 2, -4 * beta]]


for beta in (Fr(1, 3), Fr(1)):
    m = lmi(beta)
    assert m[0][0] < 0 and m[0][0] * m[1][1] - m[0][1] ** 2 > 0
    F = [[Fr(0), Fr(1)], [beta * K[0], beta * K[1]]]
    FP = [[sum(F[i][k] * P[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    assert [[FP[i][j] + FP[j][i] for j in range(2)] for i in range(2)] == m
assert lmi(Fr(1, 3))[0][0] * lmi(Fr(1, 3))[1][1] - lmi(Fr(1, 3))[0][1] ** 2 == Fr(23, 36)

PINV = np.linalg.inv(np.array(P, dtype=float))
RATE = (7 - np.sqrt(26)) / 9


def expm(X):
    k = max(0, int(np.ceil(np.log2(max(np.abs(X).sum(axis=1).max(), 1e-300)))) + 1)
    S = X / 2 ** k
    E, term = np.eye(len(X)), np.eye(len(X))
    for j in range(1, 31):
        term = term @ S / j
        E = E + term
    for _ in range(k):
        E = E @ E
    return E


def mat(beta):
    return np.array([[0.0, 1.0], [-2.0 * beta, -3.0 * beta]])


TEND, N = 12.0, 6000
TS = np.linspace(0, TEND, N + 1)
H = TS[1]


def run(beta_of_t):
    x, out = np.array([1.0, 0.0]), [np.array([1.0, 0.0])]
    for i in range(N):
        t = TS[i]
        k1 = mat(beta_of_t(t)) @ x
        k2 = mat(beta_of_t(t + H / 2)) @ (x + H / 2 * k1)
        k3 = mat(beta_of_t(t + H / 2)) @ (x + H / 2 * k2)
        k4 = mat(beta_of_t(t + H)) @ (x + H * k3)
        x = x + H / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out.append(x)
    return np.array(out)


CONST = {M: run(lambda t, M=M: 1.0 / M) for M in (1, 2, 3)}
for M, xs in CONST.items():
    for t in (1.0, 5.0):
        assert np.allclose(xs[int(round(t / H))], expm(mat(1.0 / M) * t) @ [1.0, 0.0], atol=1e-8)


def switched(t):
    """1 kg on [0, 1), 3 kg on [1, 2), and so on; the step points are grid points."""
    return 1.0 if int(np.floor(t + 1e-9)) % 2 == 0 else 1.0 / 3.0


XS = run(switched)
V = np.einsum("ij,jk,ik->i", XS, PINV, XS)
assert (np.diff(V) <= 1e-12).all()
NORM = np.linalg.norm(XS, axis=1)
BOUND = np.sqrt(3) * np.exp(-RATE * TS / 2)
assert (NORM <= BOUND + 1e-9).all()

ZA = {M: np.column_stack([TS, xs[:, 0]]) for M, xs in CONST.items()}
ZB = np.column_stack([TS, XS[:, 0]])
BU = np.column_stack([TS, BOUND])
BL = np.column_stack([TS, -BOUND])

LAB_A = {"M = 1": (5.0, 6.5, 0.1, 0.24), "M = 3": (4.2, 5.7, -0.32, -0.18)}
LAB_B = {r"\sqrt 3 \, e^{-\beta t}": (5.0, 8.4, 1.25, 1.45)}


def clear(curves, box):
    x0, x1, y0, y1 = box
    for pts in curves:
        if ((pts[:, 0] >= x0) & (pts[:, 0] <= x1) & (pts[:, 1] >= y0) & (pts[:, 1] <= y1)).any():
            return False
    return True


for box in LAB_A.values():
    assert clear(list(ZA.values()), box), box
for box in LAB_B.values():
    assert clear([ZB, BU, BL], box), box

ALT = ("Two panels with the time t from 0 to 12 across and the place z of the cart up. Left: three curves from z = 1. "
       "For 1 kg the cart creeps to 0 without a swing; for 2 kg and 3 kg it dips below 0 and comes back, the heavier "
       "load more slowly. Right: the cart with a load that jumps between 1 kg and 3 kg every second goes to 0 "
       "between two dashed curves that start at plus and minus 1.73 and shrink slowly.")


@figure("c24-stbz-polytope", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def polytope(left, right):
    left.view(-1.2, 14.6, -0.55, 1.35)
    left.axes(0, 13.7, -0.35, 1.1, xlabel="t", ylabel="z", xticks=[8, 12], yticks=[1], origin=(0, 0), over=0.2)
    for M, color, dash in ((1, "ink", "solid"), (2, "muted", "dashed"), (3, "accent", "solid")):
        left.curve(ZA[M], color=color, width=0.8, dash=dash)
    for name, c in zip(LAB_A, ("ink", "accent")):
        box = LAB_A[name]
        left.label(((box[0] + box[1]) / 2, (box[2] + box[3]) / 2), name, pos="center", color=c)
    right.view(-1.2, 14.6, -1.95, 2.0)
    right.axes(0, 13.7, -1.8, 1.8, xlabel="t", ylabel="z", xticks=[4, 8, 12], yticks=[-1, 1], origin=(0, 0),
               over=0.2)
    right.curve(BU, color="muted", width=0.6, dash="dashed")
    right.curve(BL, color="muted", width=0.6, dash="dashed")
    right.curve(ZB, color="accent", width=0.8)
    box = LAB_B[r"\sqrt 3 \, e^{-\beta t}"]
    right.label(((box[0] + box[1]) / 2, (box[2] + box[3]) / 2), r"\sqrt 3 \, e^{-\beta t}", pos="center")
