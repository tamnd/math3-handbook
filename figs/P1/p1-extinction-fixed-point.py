"""P1, Chapter 9, fig:gf-extinction-fixed-point. The extinction probability as the limit of q_{n+1} = G(q_n).

Panel (a): G(s) = 1/4 + s/4 + s^2/2 on [0, 1], the diagonal, and the staircase from q_0 = 0; the program checks
q_1 = 0.25, q_2 = 0.34375 and that q_n approaches the fixed point 1/2. Panel (b): q_n against n = 0, ..., 30 for
Poisson offspring laws with the means 0.8, 1 and 1.5; the program checks q_30 > 0.99 for the mean 0.8, the slow rise
for the mean 1 (q_30 near 1 - 2/30) and the limit 0.4172 for the mean 1.5.
"""

import math

from mhb.figlib import FULL, figure, style


def G(s):
    return 0.25 + 0.25 * s + 0.5 * s * s


STAIRS = [0.0]
for _ in range(12):
    STAIRS.append(G(STAIRS[-1]))
assert STAIRS[1] == 0.25 and STAIRS[2] == 0.34375 and abs(STAIRS[-1] - 0.5) < 0.02


def poisson_iter(mean, n):
    q = [0.0]
    for _ in range(n):
        q.append(math.exp(mean * (q[-1] - 1)))
    return q


N = 30
Q = {m: poisson_iter(m, N) for m in (0.8, 1.0, 1.5)}
assert Q[0.8][N] > 0.99
assert abs(Q[1.0][N] - (1 - 2 / N)) < 0.02
assert abs(poisson_iter(1.5, 200)[-1] - 0.41718) < 1e-4 and abs(Q[1.5][N] - 0.41718) < 1e-4

ALT = ("Two panels. (a) A rising convex curve over the unit square and the diagonal; a staircase between them "
       "climbs from the origin to the point where the curve meets the diagonal at one half. (b) Three rising "
       "sequences of dots: for the mean 0.8 they climb near 1 quickly, for the mean 1 they climb towards 1 slowly, "
       "for the mean 1.5 they level off near 0.42.")


@figure("p1-extinction-fixed-point", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def fixed_point(a, b):
    a.axes(0, 1.05, 0, 1.05, xlabel="s", ylabel="", xticks=[0.5, 1], yticks=[0.25, 0.5, 1], origin=(0, 0))
    a.segment((0, 0), (1, 1), color="muted", width=style.GRID, dash="dashed")
    a.function(G, 0, 1, color="ink", width=style.VECTOR)
    pts = [(0.0, 0.0)]
    for k in range(len(STAIRS) - 1):
        pts.append((STAIRS[k], STAIRS[k + 1]))
        pts.append((STAIRS[k + 1], STAIRS[k + 1]))
    a.polyline(pts, color="accent", width=style.VECTOR)
    for k in (1, 2, 3):
        a.helper((STAIRS[k], 0), (STAIRS[k], STAIRS[k]))
    a.label((STAIRS[1], 0), "q_1", pos="below", size="scriptsize")
    a.label((STAIRS[2], 0), "q_2", pos="below", size="scriptsize")
    a.point((0.5, 0.5), color="accent", r=1.6)
    a.point((1, 1), r=1.5)
    a.label((0.75, G(0.75)), "G", pos="above left", size="scriptsize")
    a.caption = r"$q_{n+1} = G(q_n)$"
    b.axes(0, N + 1, 0, 1.05, xlabel="n", ylabel="", xticks=[10, 20, 30], yticks=[0.417, 1],
           yticklabels=["0.417", "1"], origin=(0, 0))
    b.helper((0, 1), (N, 1))
    for m, col, hollow in ((0.8, "muted", True), (1.0, "ink", False), (1.5, "accent", False)):
        for n in range(N + 1):
            b.point((n, Q[m][n]), color=col, hollow=hollow, r=1.1)
        b.label((N, Q[m][N]), rf"\mu = {m:g}", pos="right" if m != 1.0 else "below right", size="scriptsize",
                color=col)
    b.caption = r"$q_n$ for $\operatorname{Poisson}(\mu)$ offspring"
