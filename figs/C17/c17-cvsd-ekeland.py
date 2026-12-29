"""C17, Chapter 3, fig:cvsd-ekeland. Ekeland's principle on an interval.

f(w) = g(w) for w < 2.6 and g(w) - 0.45 for w >= 2.6, with g(w) = 1.2 + 0.7 cos(1.6 w) + 0.15 w on [0, 4.6]. It is
lower semicontinuous, with a jump down at 2.6. Start x0 = 0.5, eps = f(x0) - inf f and alpha = eps/lambda = 0.5.
S(x0) = {w : f(w) + alpha |w - x0| <= f(x0)} is computed on a grid, z minimizes f over S(x0), and the program checks
the three parts of the theorem: the cone f(z) - alpha |w - z| lies under the graph and meets it only at z.
"""

import numpy as np

from mhb.figlib import FULL, figure

JUMP, DROP, ALPHA, X0 = 2.6, 0.45, 0.5, 0.5


def g(w):
    return 1.2 + 0.7 * np.cos(1.6 * w) + 0.15 * w


def f(w):
    w = np.asarray(w, dtype=float)
    return np.where(w < JUMP, g(w), g(w) - DROP)


W = np.linspace(0, 4.6, 46001)
F = f(W)
INF = F.min()
EPS = float(f(X0)) - INF
LAM = EPS / ALPHA
IN_S = F + ALPHA * np.abs(W - X0) <= float(f(X0)) + 1e-12
S0, S1 = W[IN_S].min(), W[IN_S].max()
assert np.all(IN_S[(W >= S0) & (W <= S1)])                       # S(x0) is an interval here
Z = W[IN_S][np.argmin(F[IN_S])]
FZ = float(f(Z))
assert FZ + ALPHA * abs(Z - X0) <= float(f(X0)) + 1e-12          # part 1
assert abs(Z - X0) <= LAM                                         # part 2
OFF = np.abs(W - Z) > 1e-3
assert np.all(F[OFF] > FZ - ALPHA * np.abs(W[OFF] - Z))           # part 3
assert FZ > INF + 0.01 and S1 < JUMP                              # z is not the minimizer, and S(x0) ends before the jump
assert float(f(JUMP)) < g(JUMP)                                   # at the jump f takes the lower value

ALT = ("A wavy graph over an interval with a jump down right of the middle; at the jump a filled dot marks the lower "
       "value and a hollow dot the upper one. A dashed inverted V with its vertex on the graph at a point z of a "
       "valley lies under the whole graph. A thick segment on the axis runs from the start x0 to a point past z.")


@figure("c17-cvsd-ekeland", size=(FULL, 2.4), alt=ALT)
def ekeland(c):
    c.view(-0.45, 5.0, -0.45, 2.35)
    c.axes(0, 4.6, 0, 2.0, xlabel="w", ylabel="", xticks=[], yticks=[], over=0.3, zero="")
    left = np.linspace(0, JUMP, 400, endpoint=False)
    right = np.linspace(JUMP, 4.6, 200)
    c.curve(list(zip(left, f(left))), color="accent")
    c.curve(list(zip(right, f(right))), color="accent")
    c.point((JUMP, float(f(JUMP))), r=1.5, color="accent")
    c.point((JUMP, g(JUMP)), r=1.5, color="accent", hollow=True)
    c.path([(0.0, FZ - ALPHA * Z), (Z, FZ), (4.6, FZ - ALPHA * (4.6 - Z))], color="ink", dash="dashed", width=0.8)
    c.segment((S0, 0), (S1, 0), color="ink", width=2.4)
    c.helper((X0, 0), (X0, float(f(X0))))
    c.helper((Z, 0), (Z, FZ))
    c.point((X0, float(f(X0))), r=1.6)
    c.point((Z, FZ), r=1.6)
    c.label((X0, 0), r"x_0", pos="below")
    c.label((Z, 0), r"z", pos="below")
    c.label((S1, 0), r"S(x_0)", pos="above right")
    c.label((4.2, float(f(4.2))), r"f", pos="above", color="accent")
