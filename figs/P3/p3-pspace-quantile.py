"""P3, Chapter 1, fig:pspace-quantile. The quantile transform of the mixed law, as a reflection of the graph of F.

F is the mixed law of fig:pspace-three-laws. (a) Four levels u = 0.1, 0.35, 0.75 and 0.95 on the vertical axis,
each followed across to the graph of F and down to F^{-1}(u). The level 0.35 lies in the jump of F at 1, so it goes
to the atom 1. (b) The graph of F^{-1} on (0, 1): the graph of F turned over the diagonal, with the jump made a flat
part at height 1 for u in (0.2, 0.5], and the flat parts of the Cantor staircase made jumps. The program computes
F^{-1} by bisection on the switching rule and checks F^{-1}(0.1) = 0.5, F^{-1}(0.35) = 1, F^{-1}(0.75) = 2 + 1/12
and F^{-1}(0.95) = 2 + 11/12, two points of 2 + K where the Cantor function is 1/6 and 5/6.
"""

from mhb.figlib import FULL, figure


def cantor_graph(a, b, fa, fb, d):
    if d == 0:
        return [(a, fa), (b, fb)]
    m, t = (fa + fb) / 2, (b - a) / 3
    return cantor_graph(a, a + t, fa, m, d - 1) + cantor_graph(a + 2 * t, b, m, fb, d - 1)


def cantor(x, n=45):
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    f, w = 0.0, 0.5
    for _ in range(n):
        x *= 3
        d = int(x)
        x -= d
        if d == 1:
            return f + w
        f += w * (d == 2)
        w /= 2
    return f


def F(x):
    return 0.3 * (x >= 1) + 0.4 * min(max(x / 2, 0), 1) + 0.3 * cantor(x - 2)


def Q(u, lo=-1.0, hi=4.0, tol=1e-12):
    while hi - lo > tol:
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if F(mid) >= u else (mid, hi)
    return hi


LEVELS = [0.1, 0.35, 0.75, 0.95]
WANT = [0.5, 1.0, 2 + 1 / 12, 2 + 11 / 12]
for u, w in zip(LEVELS, WANT):
    assert abs(Q(u) - w) < 1e-9, (u, Q(u), w)

CG = cantor_graph(0.0, 1.0, 0.0, 1.0, 7)
GRAPH = [[(-0.3, 0), (0, 0), (1, 0.2)], [(1, 0.5), (2, 0.7)] + [(2 + x, 0.7 + 0.3 * y) for x, y in CG] + [(3.3, 1)]]

ALT = ("Two panels. (a) The distribution function of the mixed law, with a jump from 0.2 to 0.5 at x = 1 and a "
       "Cantor staircase from 0.7 to 1 on [2, 3]. Four dashed paths start at the levels 0.1, 0.35, 0.75 and 0.95 on "
       "the vertical axis, go right to the graph and down to the x axis; the path from 0.35 meets the jump and goes "
       "down to 1. (b) The quantile function on (0, 1): a ramp to 1 at u = 0.2, a flat part at 1 up to u = 0.5, a "
       "ramp to 2 at u = 0.7 and then a rising staircase made of jumps up to 3.")


@figure("p3-pspace-quantile", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def quantile(a, b):
    a.axes(-0.3, 3.3, 0, 1, xlabel="x", ylabel="F(x)", xticks=[1, 2, 3], yticks=[0.2, 0.5, 0.7, 1],
           origin=(0, 0), over=0.15)
    for g in GRAPH:
        a.curve(g, color="ink")
    a.segment((1, 0.2), (1, 0.5), color="ink", dash="dashed", width=0.6)
    for u, q in zip(LEVELS, WANT):
        a.path([(0, u), (q, u), (q, 0)], color="accent", width=0.7, dash="dashed", arrow="->")
    a.label((0, 0.35), "u", pos="left", size="footnotesize", gap=3, color="accent")
    a.caption = r"from $u$ to $F^{-1}(u)$"
    b.axes(0, 1.05, -0.3, 3.3, xlabel="u", ylabel="F^{-1}(u)", xticks=[0.2, 0.5, 0.7, 1], yticks=[1, 2, 3],
           origin=(0, 0), over=0.08)
    # F^{-1}: the ramp 5u up to u = 0.2, the jump of F made flat at height 1, then the rest of F turned over
    b.curve([(0, 0), (0.2, 1), (0.5, 1)] + [(y, x) for x, y in GRAPH[1][:-1]], color="accent")
    b.caption = r"the quantile function $F^{-1}$"
