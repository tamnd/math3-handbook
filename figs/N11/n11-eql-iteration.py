"""N11, Chapter 11, fig:eql-iteration. The errors of Newton's method and of the frozen iteration for Scherk's data.

The mesh of the unit disc has 12 steps along the radius and 48 around the center, as Polar(0, 1, 12, 48) of
examples/N11/quasilinear. The program solves the linear problems with numpy and checks the two rates.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

M, K = 12, 48
PTS = [(0.0, 0.0)] + [(j / M * math.cos(2 * math.pi * i / K), j / M * math.sin(2 * math.pi * i / K))
                      for j in range(1, M + 1) for i in range(K)]
TRI = [(0, 1 + i, 1 + (i + 1) % K) for i in range(K)]
for J in range(M - 1):
    for I in range(K):
        A, B = 1 + J * K + I, 1 + J * K + (I + 1) % K
        TRI += [(A, A + K, B + K), (A, B + K, B)]
PTS, TRI = np.array(PTS), np.array(TRI)
FREE = 1 + (M - 1) * K
E1, E2 = PTS[TRI[:, 1]] - PTS[TRI[:, 0]], PTS[TRI[:, 2]] - PTS[TRI[:, 0]]
DET = E1[:, 0] * E2[:, 1] - E1[:, 1] * E2[:, 0]
G1 = np.stack([E2[:, 1], -E2[:, 0]], 1) / DET[:, None]
G2 = np.stack([-E1[:, 1], E1[:, 0]], 1) / DET[:, None]
GRAD = np.stack([-G1 - G2, G1, G2], 1)
AREA = abs(DET) / 2


def step(u, kind):
    """u - d, where d solves the linear problem of the method at u."""
    s = np.einsum("tk,tkx->tx", u[TRI], GRAD)
    w = np.sqrt(1 + (s ** 2).sum(1)) if kind != "harmonic" else np.ones(len(s))
    mat = np.eye(2)[None] / w[:, None, None]
    if kind == "newton":
        mat = mat - s[:, :, None] * s[:, None, :] / w[:, None, None] ** 3
    loc = np.einsum("t,tix,txy,tjy->tij", AREA, GRAD, mat, GRAD)
    big, rhs = np.zeros((len(u), len(u))), np.zeros(len(u))
    np.add.at(big, (TRI[:, :, None], TRI[:, None, :]), loc)
    np.add.at(rhs, TRI, np.einsum("t,tx,tix->ti", AREA / w, s, GRAD))
    v = u.copy()
    v[:FREE] -= np.linalg.solve(big[:FREE, :FREE], rhs[:FREE])
    return v


START = np.zeros(len(PTS))
START[FREE:] = np.log(np.cos(PTS[FREE:, 1]) / np.cos(PTS[FREE:, 0]))
START = step(START, "harmonic")


def run(kind, n):
    out = [START]
    for _ in range(n):
        out.append(step(out[-1], kind))
    return out


NEWTON, FROZEN = run("newton", 8), run("frozen", 24)
LIMIT = NEWTON[-1]
ONE = [float(abs(v - LIMIT).max()) for v in NEWTON[:6]]
TWO = [float(abs(v - LIMIT).max()) for v in FROZEN]
RATE = math.sin(1) ** 2
assert ONE[5] < 1e-14 < ONE[3], ONE
assert all(b < RATE * a for a, b in zip(TWO, TWO[1:])), TWO
assert abs(math.log(TWO[24] / TWO[23]) - math.log(TWO[23] / TWO[22])) < 0.01

ALT = ("The number of steps from 0 to 24 against the error on a logarithmic axis. The points of Newton's method fall "
       "faster and faster, to the bottom after four steps. The points of the other method lie close to a falling "
       "straight line. A dashed line above them falls a little more slowly.")


@figure("n11-eql-iteration", size=(FULL * 0.9, 2.6), aspect="auto", alt=ALT)
def draw(c):
    log = math.log10
    c.axes(0, 25, -16.6, -0.6, xlabel="k", ylabel=r"\max |u_k - u_*|", origin=(0, -16.6), xticks=[5, 10, 15, 20, 25],
           yticks=[-15, -10, -5], yticklabels=["10^{-15}", "10^{-10}", "10^{-5}"], zero="0", over=0.9)
    c.segment((0, log(TWO[0])), (24, log(TWO[0]) + 24 * log(RATE)), color="muted", width=0.9, dash="dashed")
    for err, col in ((TWO, "ink"), (ONE, "accent")):
        pts = [(k, log(max(e, 1e-16))) for k, e in enumerate(err)]
        c.path(pts, color=col, width=0.8)
        for q in pts:
            c.point(q, color=col, r=1.7)
    c.label((3, log(ONE[3])), "Newton", pos="right", math=False, color="accent", size="footnotesize", gap=6)
    c.label((17, log(TWO[17])), "frozen", pos="below left", math=False, size="footnotesize", gap=4)
