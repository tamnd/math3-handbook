"""D11, Chapter 12, fig:cgt-wythoff. The P-positions of Wythoff's game.

A position is a pair (a, b) of heaps. A move takes stones from one heap, or the same number from both; seen as a
point of the grid, it moves left, down, or diagonally down and to the left. Left: the P-positions with both
coordinates at most 20, the points (floor(k phi), floor(k phi) + k) and their mirror images, on the two dashed lines
of slope phi and 1/phi through 0. Right: the three directions of a move from the position (6, 5), with the P-positions near it as hollow dots; the
move to (3, 5) along the first arrow wins. The method: the
program finds the P-positions by backward induction on the grid and checks the formula.
"""

import math

from mhb.figlib import FULL, figure

M = 21
P = [[False] * M for _ in range(M)]
for a in range(M):
    for b in range(M):
        win = any(P[i][b] for i in range(a)) or any(P[a][j] for j in range(b)) or \
            any(P[a - d][b - d] for d in range(1, min(a, b) + 1))
        P[a][b] = not win
PHI = (1 + math.sqrt(5)) / 2
FORM = set()
for k in range(M):
    a = math.floor(k * PHI)
    FORM |= {(a, a + k), (a + k, a)}
PTS = [(a, b) for a in range(M) for b in range(M) if P[a][b]]
assert set(PTS) == {q for q in FORM if q[0] < M and q[1] < M}
assert (3, 5) in PTS and (4, 7) in PTS and (6, 10) in PTS

ALT = ("Left: a square grid from 0 to 20 in both directions with dots at the P-positions (0, 0), (1, 2), (2, 1), "
       "(3, 5), (5, 3), (4, 7), (7, 4) and so on, lying near two dashed lines through the origin. Right: a point "
       "(6, 5) with three arrows of moves: to the left, down and diagonally down to the left, and hollow dots at the P-positions near it.")


@figure("d11-cgt-wythoff", size=(FULL, 2.9), panels=2, alt=ALT, ratios=(1.3, 1.0), share=False)
def wythoff(left, right):
    s = 0.13
    for k in range(M):
        left.segment((k * s, 0), (k * s, (M - 1) * s), color="light", width=0.3)
        left.segment((0, k * s), ((M - 1) * s, k * s), color="light", width=0.3)
    for k in (0, 5, 10, 15, 20):
        left.label((k * s, 0), str(k), pos="below", size="tiny", color="muted")
        left.label((0, k * s), str(k), pos="left", size="tiny", color="muted")
    left.segment((0, 0), ((M - 1) * s / PHI, (M - 1) * s), color="muted", width=0.6, dash="dashed")
    left.segment((0, 0), ((M - 1) * s, (M - 1) * s / PHI), color="muted", width=0.6, dash="dashed")
    for (a, b) in PTS:
        left.point((a * s, b * s), color="accent", r=1.8)
    left.label((0, (M - 1) * s), "b", pos="above", size="footnotesize")
    left.label(((M - 1) * s, 0), "a", pos="right", size="footnotesize")
    t = 0.32
    for k in range(8):
        right.segment((k * t, 0), (k * t, 7 * t), color="light", width=0.3)
        right.segment((0, k * t), (7 * t, k * t), color="light", width=0.3)
    o = (6 * t, 5 * t)
    for d in [(-5.6, 0), (0, -4.6), (-4.6, -4.6)]:
        right.arrow(o, (o[0] + d[0] * t, o[1] + d[1] * t), color="ink", width=0.7)
    right.point(o, color="accent", r=2.2)
    right.label(o, "(6, 5)", pos="above right", size="scriptsize")
    for (a, b) in PTS:
        if a < 8 and b < 8:
            right.point((a * t, b * t), color="accent", r=1.6, hollow=True)
