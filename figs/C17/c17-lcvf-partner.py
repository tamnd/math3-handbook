"""C17, Chapter 2, fig:lcvf-partner. The weights of a quadratic function on l^2 and of its conjugate.

(a) The function f(x) = sum n x_n^2 has the weights n, which grow without bound, so f is finite only on sequences that
decay fast. (b) Its conjugate f*(y) = sum y_n^2 / (4n) has the weights 1/(4n), which are at most 1/4. The program
checks, on many random finite sequences, that the conjugate of one term n t^2 is s^2/(4n) and that
f*(y) <= ||y||^2 / 4.
"""

import numpy as np

from mhb.figlib import FULL, figure

N = list(range(1, 9))
W = [float(n) for n in N]
V = [1 / (4 * n) for n in N]
T = np.linspace(-20, 20, 400001)
for n in (1, 3, 8):
    for s in (-2.0, 0.5, 3.0):
        best = np.max(s * T - n * T * T)          # the conjugate of t -> n t^2 at s
        assert abs(best - s * s / (4 * n)) < 1e-6, (n, s, best)
rng = np.random.default_rng(2)
for _ in range(200):
    y = rng.normal(size=8)
    assert sum(y[k] ** 2 * V[k] for k in range(8)) <= 0.25 * float(y @ y) + 1e-12
assert max(V) == 0.25

ALT = ("Two panels of stems over n = 1 to 8. (a) The stems have the heights 1, 2, up to 8 and rise along a straight "
       "line. (b) The stems have the heights 1/4, 1/8, 1/12 and so on, and they fall towards 0 under a dashed "
       "horizontal line at height 1/4.")


@figure("c17-lcvf-partner", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def partner(a, b):
    a.view(-0.6, 9.4, -1.2, 9.6)
    a.axes(0, 8.6, 0, 8.6, xlabel="n", ylabel="", xticks=[1, 4, 8], yticks=[4, 8])
    for n, w in zip(N, W):
        a.segment((n, 0), (n, w), color="accent", width=1.0)
        a.point((n, w), color="accent")
    a.caption = r"the weights $n$ of $f$"
    b.view(-0.6, 9.4, -0.04, 0.33)
    # the axes go 0.35 units past the range in both directions, so the vertical axis ends at 0.31
    b.axes(0, 8.6, 0, -0.04, xlabel="n", ylabel="", xticks=[1, 4, 8], yticks=[0.25], yticklabels=[r"\tfrac14"])
    b.segment((0, 0.25), (8.6, 0.25), color="muted", width=0.5, dash="dashed")
    for n, v in zip(N, V):
        b.segment((n, 0), (n, v), color="accent", width=1.0)
        b.point((n, v), color="accent")
    b.caption = r"the weights $1/(4n)$ of $f^*$"
