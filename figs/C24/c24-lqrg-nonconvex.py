"""C24, Chapter 6, fig:lqrg-nonconvex. The stabilizing gains of ex:lqrg-nonconvex (Section 6.9).

A = 0, B = I_2 and Q = R = Sigma_0 = I_2, with the gains K = [[0, s], [t, 0]]. Then A_K = K, A_K^2 = st I, and the
price is C = 2 (1 + s^2) (1 + t^2) / (1 - s^2 t^2) for |st| < 1. The program checks this formula against the sum of
eq:lqrg-policy-cost and against the Stein equation of P_K, checks the prices 10 at (2, 0) and (0, 2) and 20 at (3, 0),
and draws the region |st| < 1 with the level curves C = 3, 5, 10 and 20.
"""

import numpy as np

from mhb.figlib import figure


def price(s, t):
    return 2 * (1 + s * s) * (1 + t * t) / (1 - s * s * t * t)


def price_sum(s, t, n=4000):
    K = np.array([[0, s], [t, 0]], dtype=float)
    W = np.eye(2) + K.T @ K
    tot, M = 0.0, np.eye(2)
    for _ in range(n):
        tot += np.trace(W @ M @ M.T)
        M = K @ M
    return tot


def price_stein(s, t):
    K = np.array([[0, s], [t, 0]], dtype=float)
    W = np.eye(2) + K.T @ K
    # P = K^T P K + W as a linear system
    M = np.eye(4) - np.kron(K.T, K.T)
    P = np.linalg.solve(M, W.reshape(-1, order="F")).reshape((2, 2), order="F")
    return np.trace(P)


for s, t in [(0.3, 0.5), (2, 0.1), (-1.5, 0.4), (0.9, -0.9)]:
    assert abs(price(s, t) - price_sum(s, t)) < 1e-8 * price(s, t)
    assert abs(price(s, t) - price_stein(s, t)) < 1e-9 * price(s, t)
assert price(2, 0) == 10 and price(0, 2) == 10 and price(3, 0) == 20 and price(0, 0) == 2
assert abs(1 - 1 * 1) == 0      # the midpoint (1, 1) has st = 1: the boundary

L = 3.3


def level(c, n=400):
    """The closed curve C = c: t^2 = (c - 2 - 2 s^2) / (2 + 2 s^2 + c s^2) for s^2 <= (c - 2) / 2."""
    smax = np.sqrt((c - 2) / 2)
    ss = smax * np.sin(np.linspace(-np.pi / 2, np.pi / 2, n))
    tt = np.sqrt(np.maximum(0, (c - 2 - 2 * ss ** 2) / (2 + 2 * ss ** 2 + c * ss ** 2)))
    pts = np.vstack([np.column_stack([ss, tt]), np.column_stack([ss[::-1], -tt[::-1]])])
    inside = pts[np.abs(pts[:, 0] * pts[:, 1]) < 1 - 1e-12]
    assert np.allclose(price(inside[:, 0], inside[:, 1]), c, rtol=1e-9)
    return pts


LEVELS = {c: level(c) for c in (3, 5, 10, 20)}
assert np.abs(LEVELS[20]).max() <= L


def region():
    ss = np.linspace(-L, L, 801)
    top = np.minimum(L, 1 / np.maximum(np.abs(ss), 1e-9))
    return np.vstack([np.column_stack([ss, top]), np.column_stack([ss[::-1], -top[::-1]])])


def branch(sign_s, sign_t):
    ss = np.linspace(1 / L, L, 300)
    return np.column_stack([sign_s * ss, sign_t / ss])


ALT = ("The plane of the gains s and t from -3.3 to 3.3, with the axes and their numbers at the left and bottom "
       "edges. A shaded region, bounded by the four branches of the hyperbolas st = 1 and st = -1, holds the "
       "stabilizing gains; it looks like a cross with curved sides. Inside it four closed level curves C = 3, 5, 10, "
       "20 grow from the origin along the lines s = 0 and t = 0. The numbers 3, 5, 10 and 20 stand on the line t = 0 "
       "left of the origin, each just inside its curve. Dots at (2, 0) and (0, 2) lie on the curve C = 10, and a "
       "circle at their midpoint (1, 1) lies on the boundary.")

# the numbers of the levels stand on the line t = 0 at these values of s, each between the point where the next
# smaller level meets the line and the point where its own level meets it: -sqrt((c - 2) / 2) for the level c
NUM = {3: -0.42, 5: -0.98, 10: -1.62, 20: -2.5}
# half the width of a number in units of s (about 0.09 for a digit), half its height in units of t
HALF = {3: 0.1, 5: 0.1, 10: 0.19, 20: 0.19}
HIGH = 0.11


def number_clear(c):
    """The box of the number of the level c meets no level curve."""
    x0, x1 = NUM[c] - HALF[c], NUM[c] + HALF[c]
    for pts in LEVELS.values():
        if ((pts[:, 0] >= x0) & (pts[:, 0] <= x1) & (np.abs(pts[:, 1]) <= HIGH)).any():
            return False
    return True


for lev in NUM:
    assert number_clear(lev), lev
    assert -np.sqrt((lev - 2) / 2) < NUM[lev] - HALF[lev]


@figure("c24-lqrg-nonconvex", size=(3.2, 3.2), aspect="equal", alt=ALT)
def nonconvex(c):
    c.view(-4.05, 4.0, -3.85, 3.95)
    c.region(region(), color="accent")
    for ss in (1, -1):
        for st in (1, -1):
            c.curve(branch(ss, st), color="accent", width=0.8)
    # the axes lie at the left and the bottom edge, outside the shaded region, so that no number meets a curve
    c.axes(-L, L, -L, L, xlabel="s", ylabel="t", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[-3, -2, -1, 0, 1, 2, 3],
           origin=(-L, -L), zero="", over=0.3)
    for lev, pts in LEVELS.items():
        c.curve(pts, color="ink", width=0.6)
    for lev, s in NUM.items():
        c.label((s, 0.0), f"{lev}", pos="center", size="footnotesize")
    c.point((2, 0), r=2.0)
    c.point((0, 2), r=2.0)
    c.point((1, 1), hollow=True, r=2.2)
    c.segment((2, 0), (0, 2), color="ink", dash="dashed", width=0.6)
