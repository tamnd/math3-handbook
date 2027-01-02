"""C24, Chapter 4, fig:stbz-poles. The broom on the cart under three laws u = Kx (Section 4.2).

The model is eq:stbz-cart with lambda^2 = 9.81 and the state x = (z, z', theta, theta'). The gains come from
eq:stbz-cart-poly for the closed-loop polynomials (s + 1)^2 (s + 2)^2, (s^2 + 4s + 8)^2 and (s + 3)^4. The program
checks these gains against the values printed in the chapter and the roots of each closed loop, integrates the
closed loop from x(0) = (0, 0, 0.1, 0) with Runge-Kutta steps, compares the result with the matrix exponential,
and checks that no label box meets a curve. Panel (a) shows the roots, panel (b) the control u(t) = K x(t).
"""

import numpy as np

from mhb.figlib import FULL, figure

L2 = 9.81
A = np.array([[0, 1, 0, 0], [0, 0, 0, 0], [0, 0, 0, 1], [0, 0, L2, 0]], dtype=float)
B = np.array([0, 1, 0, -1], dtype=float)
X0 = np.array([0, 0, 0.1, 0])


def expm(M):
    """exp(M) by scaling, a Taylor sum of 30 terms, and squaring."""
    k = max(0, int(np.ceil(np.log2(max(np.abs(M).sum(axis=1).max(), 1e-300)))) + 1)
    S = M / 2 ** k
    E, term = np.eye(len(M)), np.eye(len(M))
    for j in range(1, 31):
        term = term @ S / j
        E = E + term
    for _ in range(k):
        E = E @ E
    return E


def gains(c1, c2, c3, c4):
    k1 = c4 / L2
    k2 = c3 / L2
    return np.array([k1, k2, c2 + k1 + L2, c1 + k2])


NAMES = ["-1, -2", r"-2 \pm 2i", "-3"]
LAWS = dict(zip(NAMES, [gains(6, 13, 12, 4), gains(8, 32, 64, 64), gains(12, 54, 108, 81)]))
assert np.allclose(LAWS["-1, -2"], [0.4077, 1.2232, 23.2177, 7.2232], atol=1e-4)
assert np.allclose(LAWS[r"-2 \pm 2i"], [6.5240, 6.5240, 48.3340, 14.5240], atol=1e-4)
assert np.allclose(LAWS["-3"], [8.2569, 11.0092, 72.0669, 23.0092], atol=1e-4)
ROOTS = dict(zip(NAMES, [[-1, -1, -2, -2], [-2 - 2j, -2 - 2j, -2 + 2j, -2 + 2j], [-3] * 4]))
for name, K in LAWS.items():
    ev = np.linalg.eigvals(A + np.outer(B, K))
    for r in ROOTS[name]:
        assert np.min(np.abs(ev - r)) < 2e-3, (name, ev)
OPEN = np.sort(np.linalg.eigvals(A).real)
assert np.allclose(OPEN, [-np.sqrt(L2), 0, 0, np.sqrt(L2)], atol=1e-6)

TEND, N = 4.2, 4200
TS = np.linspace(0, TEND, N + 1)


def run(K):
    F = A + np.outer(B, K)
    h = TS[1]
    x, out = X0.copy(), [X0.copy()]
    for _ in range(N):
        k1 = F @ x
        k2 = F @ (x + h / 2 * k1)
        k3 = F @ (x + h / 2 * k2)
        k4 = F @ (x + h * k3)
        x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out.append(x)
    out = np.array(out)
    for t in (1.0, 3.0):
        i = int(round(t / h))
        assert np.allclose(out[i], expm(F * t) @ X0, atol=1e-8)
    return out


U = {name: np.column_stack([TS, run(K) @ K]) for name, K in LAWS.items()}
assert abs(U["-1, -2"][0, 1] - 2.3218) < 1e-3 and abs(U[r"-2 \pm 2i"][0, 1] - 4.8334) < 1e-3
assert abs(U["-3"][0, 1] - 7.2067) < 1e-3 and abs(U["-3"][:, 1].min() + 1.4852) < 2e-3

# label boxes (x0, x1, y0, y1) in data units, with the text at their middle
ULAB = {"-1, -2": (0.36, 0.96, 2.05, 2.65), r"-2 \pm 2i": (0.3, 1.1, 4.55, 5.15), "-3": (0.2, 0.5, 6.9, 7.5)}


def clear(curves, box):
    x0, x1, y0, y1 = box
    for pts in curves.values():
        if ((pts[:, 0] >= x0) & (pts[:, 0] <= x1) & (pts[:, 1] >= y0) & (pts[:, 1] <= y1)).any():
            return False
    return True


for name, box in ULAB.items():
    assert clear(U, box), name

STYLE = {"-1, -2": ("ink", 0.8, "solid"), r"-2 \pm 2i": ("ink", 0.8, "dashed"), "-3": ("accent", 1.2, "solid")}

ALT = ("Two panels. Left: the left part of the complex plane. Black dots mark -1 and -2, each twice; open circles mark -2 + 2i and -2 - 2i, each twice; and an "
       "accent dot marks -3 four times. Right: the control u against the time t from 0 to 4 for the three laws. "
       "The curves start at about 2.3, 4.8 and 7.2, fall below 0 within one second and then die out.")


@figure("c24-stbz-poles", size=(FULL, 2.3), panels=2, share=False, ratios=(1, 1.4), aspect="auto", alt=ALT)
def poles(left, right):
    left.view(-4.0, 1.9, -2.9, 2.9)
    left.axes(-3.8, 1.2, -2.6, 2.6, xlabel=r"\operatorname{Re} s", ylabel=r"\operatorname{Im} s",
              xticks=[-3, -2, -1], yticks=[-2, 2], origin=(0, 0), zero="", over=0.2)
    for z in (-1, -2):
        left.point((z, 0), r=2.0)
        left.label((z, 0), "2", pos="above", gap=3)
    for y in (2, -2):
        left.point((-2, y), hollow=True, r=2.2)
        left.label((-2, y), "2", pos="left", gap=4)
    left.point((-3, 0), color="accent", r=2.2)
    left.label((-3, 0), "4", pos="above", gap=3, color="accent")
    right.view(-0.5, 4.5, -2.2, 8.4)
    right.axes(0, 4.2, -1.8, 7.8, xlabel="t", ylabel="u", xticks=[1, 2, 3, 4], yticks=[-1, 2, 4, 6],
               yticklabels=["-1", "2", "4", "6"], origin=(0, 0), over=0.15, bare=("x1", "x2"))
    for name, pts in U.items():
        c, w, d = STYLE[name]
        right.curve(pts, color=c, width=w, dash=d)
        x0, x1, y0, y1 = ULAB[name]
        right.label(((x0 + x1) / 2, (y0 + y1) / 2), name, pos="center", color=c)
