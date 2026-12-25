"""N11, Chapter 3, fig:ewk-homogenization. Solutions of -(A(x/eps) u')' = 1 for thin layers with A = 1 and A = 4.

A has the period 1, with A = 1 on the first half and A = 4 on the second. The flux is c - x, so u' = (c -
x)/A(x/eps), and c follows from u(1) = 0. The integrals over the half layers are exact. The limit is x(1 - x)/3.2,
and the arithmetic mean gives x(1 - x)/5. The program checks that the distance to the limit falls with eps.
"""

from mhb.figlib import FULL, figure


def solve(n):
    """The solution for eps = 1/n: the constant c, and samples (x, u, u') with both one-sided slopes at the joints."""
    joints = [i / (2 * n) for i in range(2 * n + 1)]
    b = [1.0 if i % 2 == 0 else 0.25 for i in range(2 * n)]
    top = sum(b[i] * (joints[i + 1] ** 2 - joints[i] ** 2) / 2 for i in range(2 * n))
    c = top / sum(b[i] / (2 * n) for i in range(2 * n))
    out, u = [], 0.0
    for i in range(2 * n):
        x0, x1 = joints[i], joints[i + 1]
        for k in range(9):
            x = x0 + (x1 - x0) * k / 8
            out.append((x, u + b[i] * (c * (x - x0) - (x * x - x0 * x0) / 2), b[i] * (c - x)))
        u = out[-1][1]
    assert abs(u) < 1e-12
    return c, out


def limit(x):
    return x * (1 - x) / 3.2


SOL = {n: solve(n)[1] for n in (4, 8, 16)}
GAP = [max(abs(u - limit(x)) for x, u, _ in SOL[n]) for n in (4, 8, 16)]
assert GAP[0] > 1.5 * GAP[1] > 2.25 * GAP[2]
assert abs(limit(0.5) - 0.078125) < 1e-12

ALT = ("Two panels over x from 0 to 1. (a) Three wavy arches with smaller and smaller waves follow a smooth arch "
       "with the top at 0.078. A dashed arch with the top at 0.05 lies below the smooth arch; near the right end the "
       "wavy arches go below the dashed one for a short way. (b) A curve that jumps up and down between two falling "
       "lines eight times, and the straight line of the limit between them. All pass near 0 at x = 0.5.")
XS = [i / 100 for i in range(101)]


@figure("n11-ewk-homogenization", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def draw(one, two):
    one.axes(0, 1, 0, 0.09, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[0.05, 0.078], over=0.007)
    one.path([(x, limit(x)) for x in XS], color="accent", width=1.8)
    for n, col, w in ((4, "ink", 0.9), (8, "ink", 0.6), (16, "ink", 0.4)):
        one.path([(x, u) for x, u, _ in SOL[n]], color=col, width=w)
    one.path([(x, x * (1 - x) / 5) for x in XS], color="muted", width=0.9, dash="dashed")
    two.axes(0, 1, -0.6, 0.6, xlabel=None, ylabel="", xticks=[1], yticks=[-0.5, 0.5], over=0.07)
    two.label((1.07, 0), "x", pos="right", gap=2)
    two.path([(x, d) for x, _, d in SOL[8]], color="ink", width=0.8)
    two.path([(0, 0.3125), (1, -0.3125)], color="accent", width=1.6)
