"""C24, Chapter 4, fig:stbz-observer. The double integrator with an observer of the speed (Section 4.5).

The plant is x_1' = x_2, x_2' = u with y = x_1, from x(0) = (1, 0). The observer starts at (0, 0) and has L = (4, 4),
and the law is u = K xhat with K = (-1, -2). The program integrates the closed loop of eq:stbz-observer-loop with
Runge-Kutta steps, compares it with the matrix exponential, checks the closed form u = (t - 1) e^{-t} of the law
u = K x with the whole state, checks that the error obeys e' = (A - LC) e with the closed form of that equation,
and checks that no label box meets a curve. Panel (a): x_2 and its estimate. Panel (b): the two controls.
"""

import numpy as np

from mhb.figlib import FULL, figure

A = np.array([[0.0, 1.0], [0.0, 0.0]])
B = np.array([[0.0], [1.0]])
C = np.array([[1.0, 0.0]])
K = np.array([[-1.0, -2.0]])
L = np.array([[4.0], [4.0]])
M = np.block([[A, B @ K], [L @ C, A + B @ K - L @ C]])
assert np.allclose(np.poly(M), [1, 6, 13, 12, 4], atol=1e-6)


def expm(X):
    """exp(X) by scaling, a Taylor sum of 30 terms, and squaring."""
    k = max(0, int(np.ceil(np.log2(max(np.abs(X).sum(axis=1).max(), 1e-300)))) + 1)
    S = X / 2 ** k
    E, term = np.eye(len(X)), np.eye(len(X))
    for j in range(1, 31):
        term = term @ S / j
        E = E + term
    for _ in range(k):
        E = E @ E
    return E


TEND, N = 8.0, 4000
TS = np.linspace(0, TEND, N + 1)
H = TS[1]
Y = [np.array([1.0, 0.0, 0.0, 0.0])]
for _ in range(N):
    y = Y[-1]
    k1 = M @ y
    k2 = M @ (y + H / 2 * k1)
    k3 = M @ (y + H / 2 * k2)
    k4 = M @ (y + H * k3)
    Y.append(y + H / 6 * (k1 + 2 * k2 + 2 * k3 + k4))
Y = np.array(Y)
for t in (0.5, 2.0, 6.0):
    i = int(round(t / H))
    assert np.allclose(Y[i], expm(M * t) @ Y[0], atol=1e-9)
# the error e = x - xhat obeys e' = (A - LC) e, with the double root -2: e = (1 - 2t, -4t) e^{-2t} from e(0) = (1, 0)
E = Y[:, :2] - Y[:, 2:]
assert np.allclose(E[:, 0], (1 - 2 * TS) * np.exp(-2 * TS), atol=1e-9)
assert np.allclose(E[:, 1], -4 * TS * np.exp(-2 * TS), atol=1e-9)
U_OBS = Y[:, 2:] @ K[0]
U_FULL = (TS - 1) * np.exp(-TS)

X2 = np.column_stack([TS, Y[:, 1]])
XH2 = np.column_stack([TS, Y[:, 3]])
UO = np.column_stack([TS, U_OBS])
UF = np.column_stack([TS, U_FULL])
assert abs(U_OBS[0]) < 1e-12 and abs(U_FULL[0] + 1) < 1e-12
assert U_OBS.min() < -1 and 0.6 < U_OBS.max() < 0.7

# label boxes (x0, x1, y0, y1) in data units, with the text at their middle
LAB_A = {"x_2": (1.6, 2.2, -0.92, -0.80), r"\hat x_2": (0.6, 1.3, 0.24, 0.38)}
LAB_B = {r"u = K \hat x": (2.4, 3.8, 0.55, 0.7), "u = Kx": (1.2, 2.5, -0.5, -0.35)}


def clear(curves, box):
    x0, x1, y0, y1 = box
    for pts in curves:
        if ((pts[:, 0] >= x0) & (pts[:, 0] <= x1) & (pts[:, 1] >= y0) & (pts[:, 1] <= y1)).any():
            return False
    return True


for box in LAB_A.values():
    assert clear([X2, XH2], box), box
for box in LAB_B.values():
    assert clear([UO, UF], box), box

ALT = ("Two panels with the time t from 0 to 8 across. Left: the speed x_2 starts at 0, dips below 0 and comes back "
       "to 0; its estimate starts at 0, first rises to about 0.37, swings down to about -0.4 and then joins the "
       "speed after about three seconds. "
       "Right: the control of the observer starts at 0, dips below -1, rises to a bump of about 0.65 and dies out; "
       "the control of the whole "
       "state starts at -1 and rises to a small positive bump before it dies out.")


@figure("c24-stbz-observer", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def observer(left, right):
    for ax, curves, labs, yl, tk in ((left, (X2, XH2), LAB_A, "x_2", -0.5), (right, (UO, UF), LAB_B, "u", 0.5)):
        lo = min(c[:, 1].min() for c in curves)
        hi = max(c[:, 1].max() for c in curves)
        ax.view(-0.9, 8.9, lo - 0.35, hi + 0.35)
        ax.axes(0, 8.4, lo - 0.15, hi + 0.15, xlabel="t", ylabel=yl, xticks=[2, 4, 6, 8], yticks=[tk],
                yticklabels=[str(tk)], origin=(0, 0), over=0.2)
        ax.curve(curves[0], color="ink", width=0.8)
        ax.curve(curves[1], color="accent")
        for (name, box), c in zip(labs.items(), ("ink", "accent")):
            ax.label(((box[0] + box[1]) / 2, (box[2] + box[3]) / 2), name, pos="center", color=c)
