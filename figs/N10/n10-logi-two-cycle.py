"""N10, Chapter 7, fig:logi-two-cycle. The birth of the 2-cycle of the logistic map f(x) = mu x (1 - x) at mu = 3.

(a) The graph of f^2 near the fixed point p = 1 - 1/mu at mu = 2.8, 3 and 3.2. Its slope at p is (2 - mu)^2, below 1,
equal to 1 and above 1, and at mu = 3.2 the graph crosses the diagonal twice more, at the points q_1 < p < q_2 of
the 2-cycle. (b) The fixed point p and the 2-cycle q_1, q_2 = ((mu + 1) -+ sqrt((mu + 1)(mu - 3))) / (2 mu) against mu
on [2.6, 3.6], solid where they attract and dashed where they repel: p repels for mu > 3, and the cycle, of
multiplier 4 + 2 mu - mu^2, attracts up to 1 + sqrt 6. The program checks the slopes, the cycle at mu = 3.2 and the
multiplier at 1 + sqrt 6.
"""

import math

from n10kit import draw_graph, graph_square, iterate, logistic

from mhb.figlib import FULL, figure, style

MUS = [2.8, 3.0, 3.2]
for mu in MUS:
    p = 1 - 1 / mu
    h = 1e-6
    f2 = iterate(logistic(mu), 2)
    slope = (f2(p + h) - f2(p - h)) / (2 * h)
    assert abs(slope - (2 - mu) ** 2) < 1e-6


def cycle(mu):
    r = math.sqrt((mu + 1) * (mu - 3))
    return (mu + 1 - r) / (2 * mu), (mu + 1 + r) / (2 * mu)


Q1, Q2 = cycle(3.2)
f = logistic(3.2)
assert abs(f(Q1) - Q2) < 1e-14 and abs(f(Q2) - Q1) < 1e-14
MU2 = 1 + math.sqrt(6)
assert abs(4 + 2 * MU2 - MU2 ** 2 + 1) < 1e-12
A, B = 0.45, 0.9          # the window of panel (a)
SY = 2.0                  # panel (b) stretches x by SY

ALT = ("Two panels. Left: a magnified square around the fixed point with the dashed diagonal and three graphs of "
       "the second iterate, for mu = 2.8, 3 and 3.2; the steepest one, for 3.2, crosses the diagonal three times, "
       "at q1, p and q2. Right: x against mu; the fixed point is a rising curve, solid up to mu = 3 and dashed "
       "after; at 3 two solid branches split off from it, above and below, and turn dashed at 1 plus the square "
       "root of 6.")


@figure("n10-logi-two-cycle", size=(FULL, 2.5), panels=2, share=False, ratios=(1, 1.35), alt=ALT)
def two_cycle(a, b):
    graph_square(a, A, B, ticks=[], xlabel="x")
    for mu, col in zip(MUS, ["muted", "ink", "accent"]):
        draw_graph(a, iterate(logistic(mu), 2), A, B, color=col)
    for mu, pos in zip(MUS, ["below right", "below right", "right"]):
        p = 1 - 1 / mu
        a.point((p, p), color="ink", r=1.3)
    a.label((0.6, 0.8), r"\mu = 3.2", color="accent", pos="center")
    a.label((0.80, 0.60), r"\mu = 2.8", color="muted", pos="center")
    a.point((Q1, Q1), "q_1", pos="above left", color="accent", r=1.6)
    a.point((Q2, Q2), "q_2", pos="below right", color="accent", r=1.6)
    a.caption = r"$f^2$ near $p$"
    m0, m1 = 2.6, 3.6
    b.view(m0 - 0.05, m1 + 0.12, SY * 0.38 - 0.08, SY * 0.92 + 0.1)
    b.axes(m0, m1, SY * 0.4, SY * 0.9, xlabel=r"\mu", ylabel="x", xticks=[3, MU2],
           xticklabels=["3", r"1+\sqrt{6}"], yticks=[SY * 0.5, SY * 0.75], yticklabels=["0.5", "0.75"],
           origin=(m0, SY * 0.4), zero="", over=0.06)
    n = 120
    fix = lambda mu: SY * (1 - 1 / mu)
    b.curve([(m0 + (3 - m0) * k / n, fix(m0 + (3 - m0) * k / n)) for k in range(n + 1)], color="ink")
    b.curve([(3 + (m1 - 3) * k / n, fix(3 + (m1 - 3) * k / n)) for k in range(n + 1)], color="ink",
            dash="dashed", width=style.VECTOR)
    for i in range(2):
        solid = [(3 + (MU2 - 3) * (k / n) ** 2, SY * cycle(3 + (MU2 - 3) * (k / n) ** 2)[i]) for k in range(n + 1)]
        dashed = [(MU2 + (m1 - MU2) * k / n, SY * cycle(MU2 + (m1 - MU2) * k / n)[i]) for k in range(n + 1)]
        b.curve(solid, color="accent")
        b.curve(dashed, color="accent", dash="dashed", width=style.VECTOR)
    b.label((2.75, SY * (1 - 1 / 2.75)), "p", pos="above left")
    b.label((3.3, SY * cycle(3.3)[1]), "q_2", pos="above left", color="accent")
    b.label((3.3, SY * cycle(3.3)[0]), "q_1", pos="below left", color="accent")
    b.caption = r"the cycle against $\mu$"
