"""N10, Chapter 1, fig:orb-two-cycle. The 2-cycle of the logistic map f(x) = mu x (1 - x) with mu = 3.3.

(a) The cobweb of the cycle {q1, q2} is a square with two corners on the graph of f and two on the diagonal. (b) The
graph of f^2 meets the diagonal at four points: 0 and p = 1 - 1/mu, which are fixed by f, and q1 and q2, which f
swaps. The program checks that q1, q2 = ((mu + 1) -+ sqrt((mu + 1)(mu - 3))) / (2 mu) satisfy f(q1) = q2 and
f(q2) = q1, that f^2(x) - x changes sign exactly at these four points on a grid of 4001 points of [0, 1], and that
the derivative of f^2 at q1, the product f'(q1) f'(q2), is 4 + 2 mu - mu^2 = -0.29, so that the cycle attracts.
"""

import math

from n10kit import draw_graph, graph_square, iterate, logistic

from mhb.figlib import FULL, figure, style

MU = 3.3
f = logistic(MU)
f2 = iterate(f, 2)
R = math.sqrt((MU + 1) * (MU - 3))
Q1, Q2 = (MU + 1 - R) / (2 * MU), (MU + 1 + R) / (2 * MU)
P = 1 - 1 / MU
assert abs(f(Q1) - Q2) < 1e-14 and abs(f(Q2) - Q1) < 1e-14
xs = [k / 4000 for k in range(4001)]
sg = [f2(x) - x for x in xs]
changes = [xs[k] for k in range(4000) if sg[k] == 0 or sg[k] * sg[k + 1] < 0]
assert len(changes) == 4, changes
for c, r in zip(changes, [0, Q1, P, Q2]):
    assert abs(c - r) < 1e-3
M = MU * (1 - 2 * Q1) * MU * (1 - 2 * Q2)
assert abs(M - (4 + 2 * MU - MU ** 2)) < 1e-12 and abs(M + 0.29) < 1e-12

ALT = ("Two square graphs over [0, 1] with the dashed diagonal. Left: the hump of the logistic map and a square in "
       "accent whose corners alternate between the hump and the diagonal, at the two points of the cycle. Right: "
       "the graph of the second iterate, with two humps and a dip, meets the diagonal at four marked points: 0, "
       "q1, p and q2.")


@figure("n10-orb-two-cycle", size=(FULL, 2.45), panels=2, share=False, alt=ALT)
def two_cycle(a, b):
    graph_square(a, 0, 1, ticks=[0.5, 1])
    draw_graph(a, f, 0, 1)
    a.path([(Q1, Q1), (Q1, Q2), (Q2, Q2), (Q2, Q1), (Q1, Q1)], color="accent", width=style.VECTOR)
    a.point((Q1, Q1), "q_1", pos="below right", r=1.6)
    a.point((Q2, Q2), "q_2", pos="below right", r=1.6)
    a.caption = r"the cycle under $f$"
    graph_square(b, 0, 1, ticks=[0.5, 1])
    draw_graph(b, f2, 0, 1)
    for x, lab, pos in [(Q1, "q_1", "below right"), (P, "p", "below right"), (Q2, "q_2", "above left")]:
        b.point((x, x), lab, pos=pos, color="accent", r=1.6)
    b.point((0, 0), color="accent", r=1.6)
    b.caption = r"the graph of $f^2$"
