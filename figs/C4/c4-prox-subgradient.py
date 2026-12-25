"""C4, Chapter 10, fig:prox-subgradient. The subgradient method on f(x, y) = |x| + 2|y| from (2, 1).

The subgradient is (sign x, 2 sign y) with sign 0 = 0, and the step is alpha_k = R/(G sqrt(k)) at step k with
R = ||x_0 - x*|| = sqrt 5 and G = sqrt 5, so alpha_k = 1/sqrt(k), as Subgradient and TestSubgradient in
examples/C4/proximal. The values f(x_k) go up at 499 of the first 1000 steps, so the method is not a descent method.
The best value up to step k is 3 at k = 1, 0.332 at k = 10, 0.0312707 at k = 100 and 1.60e-5 at k = 1000; the
program checks these values and that the best value stays under the bound (R^2 + G^2 sum alpha_j^2)/(2 sum alpha_j)
of thm:prox-subgradient-rate. Panel (a) draws the level sets f = 1, 2, 3, 4 and the iterates x_0 to x_24; panel (b)
draws f(x_k), the best value and the bound against k on logarithmic axes."""

import math

from mhb.figlib import FULL, figure


def sign(v):
    return 1.0 if v > 0 else -1.0 if v < 0 else 0.0


def f(p):
    return abs(p[0]) + 2 * abs(p[1])


def run(n):
    x, xs = (2.0, 1.0), [(2.0, 1.0)]
    for k in range(1, n + 1):
        a = 1 / math.sqrt(k)
        x = (x[0] - a * sign(x[0]), x[1] - 2 * a * sign(x[1]))
        xs.append(x)
    return xs


K = 1000
XS = run(K)
FS = [f(p) for p in XS]
BEST = [FS[0]]
for v in FS[1:]:
    BEST.append(min(BEST[-1], v))
BOUND = [None]
s1 = s2 = 0.0
for k in range(1, K + 1):
    s1, s2 = s1 + 1 / math.sqrt(k), s2 + 1 / k
    BOUND.append((5 + 5 * s2) / (2 * s1))
    assert BEST[k] <= BOUND[k]
assert sum(FS[k + 1] > FS[k] for k in range(K)) == 499
assert BEST[1] == 3 and abs(BEST[10] - 0.332159) < 1e-6 and abs(BEST[100] - 0.0312707) < 1e-7
assert abs(BEST[1000] - 1.5967e-5) < 1e-9
Y0, Y1 = -5.0, 1.0

ALT = ("Two panels. (a) The nested diamonds |x| + 2|y| = 1, 2, 3 and 4 around the origin and a path of 24 iterates "
       "from (2, 1). The path jumps to (1, -1), then zigzags across the x axis, back and forth between points above "
       "and below the axis, and creeps toward the origin. (b) Against k from 1 to 1000 on logarithmic axes: the "
       "values f(x_k) jump up and down between two bands, the best value so far falls from 3 to about 2 10^-5, and "
       "the dashed bound of order 1/sqrt(k) stays above both.")


@figure("c4-prox-subgradient", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def subgradient(a, b):
    a.view(-2.6, 2.9, -1.6, 1.9)
    a.axes(-2.3, 2.4, -1.4, 1.62, xlabel="x", ylabel="y", xticks=(), yticks=(), zero="", over=0.2)
    for v in (1, 2, 3, 4):
        a.polygon([(v, 0), (0, v / 2), (-v, 0), (0, -v / 2)], color="muted", width=0.5)
    a.polyline(XS[:25], color="series1", width=0.8)
    for p in XS[:25]:
        a.point(p, color="series1", r=1.1)
    a.point(XS[0], color="ink", r=1.5)
    a.label(XS[0], "x_0", pos="above right", size="footnotesize", halo=True)
    a.label(XS[1], "x_1", pos="below right", size="footnotesize", halo=True)
    a.caption = "the iterates"
    # panel (b) uses (log10 k, log10(v)/2), so that the equal aspect of panel (a) suits it too
    b.view(-0.35, 3.45, (Y0 - 1.0) / 2, (Y1 + 0.5) / 2)
    b.axes(0, 3.1, Y0 / 2, Y1 / 2, xlabel="k", ylabel="", origin=(0, Y0 / 2), zero="", over=0.2,
           xticks=[0, 1, 2, 3], xticklabels=["1", "10", "10^{2}", "10^{3}"],
           yticks=[-2, -1, 0], yticklabels=["10^{-4}", "10^{-2}", "1"])
    ks = range(1, K + 1)
    pick = sorted({k + d for j in range(0, 61) for k in [round(10 ** (j / 20))] for d in (0, 1) if k + d <= K})
    for k in pick:
        b.point((math.log10(k), math.log10(FS[k]) / 2), color="series1", r=0.7)
    b.curve([(math.log10(k), math.log10(BOUND[k]) / 2) for k in ks], color="series3", width=0.8, dash="dashed")
    b.curve([(math.log10(k), math.log10(BEST[k]) / 2) for k in ks], color="series2", width=1.1)
    b.label((2.55, -0.45), r"f(x_k)", pos="below", color="series1")
    b.label((1.0, math.log10(BOUND[10]) / 2), r"\text{bound}", pos="above right", color="series3")
    b.label((2.2, math.log10(BEST[158]) / 2), r"\text{best}", pos="below left", color="series2")
    b.caption = r"values against $k$"
