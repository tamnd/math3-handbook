"""P4, Chapter 1, fig:kext-compact. The compact sets of the proof of the extension theorem.

No random numbers. Panel (a) draws a base B in the plane S^J, J = {t_1, t_2}, as a tinted blob with a dashed edge,
and inside it a compact set K, a smaller closed blob. Panel (b) draws compact windows at the times t_1, ..., t_4,
three paths x^1, x^2, x^3, where x^n passes through the first n windows, and a limit path y through all four. The
program checks that K lies inside B, that x^n meets the first n windows and that y meets all of them.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def blob(cx, cy, r, wob, n=160):
    a = np.linspace(0, 2 * math.pi, n, endpoint=False)
    rr = r * (1 + wob * np.sin(3 * a) + 0.5 * wob * np.cos(5 * a))
    return np.stack([cx + rr * np.cos(a), cy + rr * np.sin(a)], axis=1)


B = blob(2.0, 2.0, 1.5, 0.12)
KS = blob(2.05, 1.95, 1.05, 0.08)
rB = np.hypot(B[:, 0] - 2.0, B[:, 1] - 2.0)
rK = np.hypot(KS[:, 0] - 2.0, KS[:, 1] - 2.0)
assert np.all(rK < rB - 0.05)

TIMES = [1.0, 2.0, 3.0, 4.0]
WIN = [(0.8, 1.6), (1.4, 2.0), (0.6, 1.2), (1.6, 2.4)]
GRID = np.linspace(0, 4.5, 91)


def path(vals, tail):
    knots_t = [0.0] + TIMES + [4.5]
    knots_y = [1.0] + vals + [tail]
    return np.interp(GRID, knots_t, knots_y)


Y = [1.2, 1.7, 0.9, 2.0]
X = [[1.0, 2.6, 2.4, 0.4], [1.5, 1.5, 1.9, 2.9], [1.3, 1.8, 1.1, 0.3]]
for n, x in enumerate(X, start=1):
    assert all(WIN[k][0] <= x[k] <= WIN[k][1] for k in range(n))
    assert not WIN[n][0] <= x[n] <= WIN[n][1]
assert all(WIN[k][0] <= Y[k] <= WIN[k][1] for k in range(4))

ALT = ("Two panels. (a) A large tinted blob B with a dashed edge, and inside it a smaller blob K with a solid "
       "edge. (b) Four short vertical bars at four times; three grey paths that pass through the first one, two "
       "and three bars, and a coloured path that passes through all four bars.")


@figure("p4-kext-compact", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def compact(a, b):
    a.axes(0, 4, 0, 4, xlabel="x_{t_1}", ylabel="x_{t_2}", xticks=(), yticks=(), over=0.15, zero="")
    a.region(B.tolist(), color="accent", k=0.9)
    a.path(B.tolist() + [B[0].tolist()], color="accent", width=0.6, dash="dashed")
    a.region(KS.tolist(), color="accent", k=0.65, edge="accent", width=0.9)
    a.label((3.25, 3.35), "B", pos="center", size="footnotesize")
    a.label((2.05, 1.95), "K", pos="center", size="footnotesize")
    a.caption = r"$K \subseteq B$ in $S^J$"
    b.axes(0, 4.6, 0, 3.2, xlabel="t", ylabel="", xticks=TIMES, yticks=(),
           xticklabels=["t_1", "t_2", "t_3", "t_4"], over=0.15, zero="")
    for x in X:
        b.curve(list(zip(GRID.tolist(), path(x, x[-1]).tolist())), color="muted", width=0.5)
    b.curve(list(zip(GRID.tolist(), path(Y, Y[-1]).tolist())), color="accent", width=1.0)
    for t, (lo, hi) in zip(TIMES, WIN):
        b.segment((t, lo), (t, hi), color="ink", width=2.2)
    b.label((4.5, Y[-1]), "y", pos="right", size="footnotesize", color="accent")
    b.caption = r"windows, paths $x^n$ and the limit $y$"
