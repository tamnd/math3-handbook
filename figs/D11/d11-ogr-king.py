"""D11, Chapter 9, fig:ogr-king. A player of top score reaches everyone in at most two steps.

Left: the tournament of fig:ogr-opening. Player 0 has the top score 3. The arrows from 0 to the players 1, 2 and 3
it beats are coloured, and the arrows 2 -> 4 and 3 -> 5 that reach the other two players in a second step are thick.
Right: the proof. If a player w were not reached, w would beat x and each player that x beats, and the score of w
would be larger than the score of x. The method: the program checks that 0 has the top score, that 0 beats 1, 2 and
3, that 2 beats 4 and 3 beats 5, and that every player of top score is a king.
"""

import math

from mhb.figlib import FULL, figure, tint

N = 6


def beats(u, v):
    d = (v - u) % N
    return d in (1, 2) or (d == 3 and u < 3)


SCORE = [sum(beats(u, v) for v in range(N) if v != u) for u in range(N)]
KING = 0
assert SCORE[KING] == max(SCORE)
OUT = [v for v in range(N) if v != KING and beats(KING, v)]
assert OUT == [1, 2, 3]
SECOND = [(2, 4), (3, 5)]
assert all(beats(a, b) and a in OUT and b not in OUT and b != KING for a, b in SECOND)
for x in range(N):
    if SCORE[x] == max(SCORE):
        for v in range(N):
            assert v == x or beats(x, v) or any(beats(x, w) and beats(w, v) for w in range(N))

POS = {v: (math.cos(math.pi / 2 - 2 * math.pi * v / N), math.sin(math.pi / 2 - 2 * math.pi * v / N)) for v in range(N)}
R = 0.11
ALT = ("Left: six dots on a circle, numbered 0 to 5, with one arrow between each two. The arrows from 0 to 1, 2 and 3 "
       "are coloured; the arrows from 2 to 4 and from 3 to 5 are thick and black; the other arrows are grey. Right: a "
       "dot x, an oval with three dots that x beats, and a dot w with dashed arrows to x and to the three dots in the "
       "oval.")


def short(p, q, r=R):
    dx, dy = q[0] - p[0], q[1] - p[1]
    d = math.hypot(dx, dy)
    return (p[0] + dx * r / d, p[1] + dy * r / d), (q[0] - dx * r / d, q[1] - dy * r / d)


@figure("d11-ogr-king", size=(FULL, 2.3), panels=2, alt=ALT)
def king(left, right):
    hot = {(KING, v) for v in OUT}
    for u in range(N):
        for v in range(N):
            if u != v and beats(u, v) and (u, v) not in hot and (u, v) not in SECOND:
                a, b = short(POS[u], POS[v])
                left.arrow(a, b, color=tint("ink", 0.35), width=0.5)
    for u, v in SECOND:
        a, b = short(POS[u], POS[v])
        left.arrow(a, b, color="ink", width=1.4)
    for u, v in hot:
        a, b = short(POS[u], POS[v])
        left.arrow(a, b, color="accent", width=1.6)
    for v in range(N):
        left.point(POS[v], r=2.4)
        x, y = POS[v]
        left.label((1.22 * x, 1.22 * y), str(v), pos="center")
    # right: the proof
    x = (0.0, 0.9)
    outs = [(-0.7, -0.4), (0.0, -0.4), (0.7, -0.4)]
    w = (1.7, 0.9)
    right.path([(1.05 * math.cos(2 * math.pi * t / 72), -0.4 + 0.3 * math.sin(2 * math.pi * t / 72)) for t in range(72)],
               color="muted", width=0.5, closed=True)
    for p in outs:
        a, b = short(x, p)
        right.arrow(a, b, color="accent", width=1.2)
        right.point(p, r=2.2)
        a, b = short(w, p)
        right.arrow(a, b, color="ink", width=0.8, dash="dashed")
    a, b = short(w, x)
    right.arrow(a, b, color="ink", width=0.8, dash="dashed")
    right.point(x, r=2.4)
    right.point(w, r=2.4)
    right.label((x[0], x[1] + 0.2), "x", pos="center")
    right.label((w[0], w[1] + 0.2), "w", pos="center")
    right.text((0.0, -0.9), "the players that $x$ beats", size="footnotesize")
