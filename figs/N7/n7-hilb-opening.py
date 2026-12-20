"""N7, Chapter 2, fig:hilb-opening. The best quadratics for |x| on [-1, 1] in the sup norm and in L^2.

The sup norm: q(x) = x^2 + 1/8, with the error |x| - q taking the values -1/8, 1/8, -1/8, 1/8, -1/8 at the points
-1, -1/2, 0, 1/2, 1. The L^2 norm: p(x) = 3/16 + 15/16 x^2, the projection on the quadratics, with the squared error
1/96. The program checks the sup error of q, the alternation points, the squared L^2 errors of p and of q, and the
value -3/16 of |x| - p at 0.
"""

from mhb.figlib import FULL, figure


def f(x):
    return abs(x)


def q(x):
    return x * x + 1 / 8


def p(x):
    return 3 / 16 + 15 / 16 * x * x


N = 20000
MID = [-1 + (i + 0.5) * 2 / N for i in range(N)]
GRID = [-1 + i * 2 / N for i in range(N + 1)]
assert abs(max(abs(f(x) - q(x)) for x in GRID) - 1 / 8) < 1e-12
for x, s in zip((-1, -0.5, 0, 0.5, 1), (-1, 1, -1, 1, -1)):
    assert abs(f(x) - q(x) - s / 8) < 1e-15
L2P = sum((f(x) - p(x)) ** 2 for x in MID) * 2 / N
L2Q = sum((f(x) - q(x)) ** 2 for x in MID) * 2 / N
assert abs(L2P - 1 / 96) < 1e-7 and L2Q > L2P
assert abs(f(0) - p(0) + 3 / 16) < 1e-15

ALT = ("Two panels. Left: on the interval from -1 to 1, the V-shaped graph of |x|, the parabola q(x) = x squared plus "
       "1/8, best in the sup norm, and the flatter parabola p(x) = 3/16 plus 15/16 x squared, best in the mean square. "
       "Right: the two errors. The error of q swings between -1/8 and 1/8 five times, at -1, -1/2, 0, 1/2 and 1, "
       "between two dotted lines. The error of p dips to -3/16 at 0 and is smaller elsewhere.")


@figure("n7-hilb-opening", size=(FULL * 0.95, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def opening(left, right):
    left.axes(-1.05, 1.05, 0, 1.15, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[0.5, 1], over=0.06,
              origin=(0, 0), zero="")
    left.path([(-1, 1), (0, 0), (1, 1)], color="ink", width=1.2)
    left.function(q, -1, 1, n=200, color="series1", width=0.9, dash="dashed")
    left.function(p, -1, 1, n=200, color="series2", width=0.9)
    left.label((0.75, q(0.75)), "q", pos="above left", size="scriptsize", color="series1", gap=2)
    left.label((-0.85, p(-0.85)), "p", pos="below left", size="scriptsize", color="series2", gap=2)
    left.label((0.55, f(0.55)), "|x|", pos="above left", size="scriptsize", gap=2)
    left.caption = "the two best quadratics"
    right.axes(-1.05, 1.2, -0.22, 0.17, xlabel="x", ylabel="", xticks=[-0.5, 0.5],
               xticklabels=[r"-\tfrac12", r"\tfrac12"], yticks=[], over=0.03, zero="")
    for s in (-1, 1):
        right.segment((-1, s / 8), (1, s / 8), color="muted", width=0.4, dash="dotted")
        right.label((1, s / 8), r"\tfrac18" if s > 0 else r"-\tfrac18", pos="right", size="footnotesize", gap=3)
    right.function(lambda x: f(x) - q(x), -1, 1, n=400, color="series1", width=0.9, dash="dashed")
    right.function(lambda x: f(x) - p(x), -1, 1, n=400, color="series2", width=0.9)
    right.label((0.5, 0.125), "f - q", pos="above", size="scriptsize", color="series1", gap=2)
    right.label((0, -3 / 16), "f - p", pos="right", size="scriptsize", color="series2", gap=3)
    right.caption = "the errors"
