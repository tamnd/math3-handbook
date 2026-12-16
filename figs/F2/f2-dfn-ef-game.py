"""F2, Chapter 9, fig:dfn-ef-game. A game of three rounds on L_8 (top) and L_9 (bottom), with Duplicator playing the
distance strategy of prop:dfn-linear-orders-rank. The end points 0, 9 and 0, 10 are matched before the game.

The program plays the strategy for the moves of Spoiler drawn here (4 in L_8, 7 in L_9, 5 in L_8), checks that the
answers are 4, 6 and 5, and checks that the final map keeps the order.
"""

from mhb.figlib import FULL, figure

M, K, N = 8, 9, 3


def answer(pairs, x, side, e):
    """Duplicator's answer to x played on side 0 (L_M) or 1 (L_K), with threshold e."""
    o = 1 - side
    for p in pairs:
        if p[side] == x:
            return p[o]
    lo = max((p for p in pairs if p[side] < x), key=lambda p: p[side])
    hi = min((p for p in pairs if p[side] > x), key=lambda p: p[side])
    if hi[side] - lo[side] == hi[o] - lo[o]:
        return lo[o] + (x - lo[side])
    if x - lo[side] < e:
        return lo[o] + (x - lo[side])
    if hi[side] - x < e:
        return hi[o] - (hi[side] - x)
    return lo[o] + e


MOVES = [(4, 0), (7, 1), (5, 0)]
pairs = [(0, 0), (M + 1, K + 1)]
answers = []
for i, (x, side) in enumerate(MOVES):
    y = answer(pairs, x, side, 2 ** (N - i - 1))
    answers.append(y)
    pairs.append((x, y) if side == 0 else (y, x))
assert answers == [4, 6, 5]
assert all((a < a2) == (b < b2) and (a == a2) == (b == b2) for a, b in pairs for a2, b2 in pairs)
PLAYED = pairs[2:]

ALT = ("Two rows of points: L 8 on top with points 1 to 8, and L 9 below with points 1 to 9. The end points 0 and 9 on "
       "top and 0 and 10 below are hollow and joined by light dashed segments. Three pairs are joined by segments "
       "labelled with the round: round 1 joins 4 on top to 4 below, round 2 joins 6 on top to 7 below, round 3 joins 5 "
       "on top to 5 below. The point chosen by Spoiler in each round is drawn in accent.")

H_IN = 1.4


@figure("f2-dfn-ef-game", size=(FULL, H_IN), alt=ALT)
def ef_game(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    x0, dx = 1.6, 1.1
    yt, yb = H - 0.75, 0.6
    c.label((0.1, yt), r"L_8", pos="right", size="small", gap=0)
    c.label((0.1, yb), r"L_9", pos="right", size="small", gap=0)
    for a, b in [(0, 0), (M + 1, K + 1)]:
        c.segment((x0 + a * dx, yt), (x0 + b * dx, yb), color="light", width=0.4, dash="dashed")
    for (a, b), (x, side), r in zip(PLAYED, MOVES, (1, 2, 3)):
        c.segment((x0 + a * dx, yt), (x0 + b * dx, yb), color="muted", width=0.5)
        mx = x0 + 0.5 * (a + b) * dx
        c.label((mx, 0.5 * (yt + yb)), rf"{r}", pos="right", size="footnotesize", color="accent")
    spoiler = {(x, side) for x, side in MOVES}
    for k in range(M + 2):
        c.point((x0 + k * dx, yt), label=rf"{k}", pos="above", hollow=k in (0, M + 1),
                color="accent" if (k, 0) in spoiler else "ink")
    for k in range(K + 2):
        c.point((x0 + k * dx, yb), label=rf"{k}", pos="below", hollow=k in (0, K + 1),
                color="accent" if (k, 1) in spoiler else "ink")
