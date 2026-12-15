"""D11, Chapter 9, fig:ogr-opening. A tournament on six players and a path through all of them.

Six players sit on a circle. Player i beats i + 1 and i + 2 (mod 6), and for i < 3 also i + 3, so the scores are
3, 3, 3, 2, 2, 2. The arrows of a path through all six players, found by the insertion of Rédei's proof, are drawn
thick. The method: the program builds the path by inserting the players 0, ..., 5 one at a time, checks that each
player on it beats the next, and checks the scores.
"""

import math

from mhb.figlib import FULL, figure, tint

N = 6


def beats(u, v):
    d = (v - u) % N
    return d in (1, 2) or (d == 3 and u < 3)


for u in range(N):
    for v in range(N):
        if u != v:
            assert beats(u, v) != beats(v, u)
SCORES = [sum(beats(u, v) for v in range(N) if v != u) for u in range(N)]
assert SCORES == [3, 3, 3, 2, 2, 2]


def insertion_path():
    p = []
    for v in range(N):
        if not p or beats(v, p[0]):
            p.insert(0, v)
        elif beats(p[-1], v):
            p.append(v)
        else:
            lo, hi = 0, len(p) - 1
            while hi - lo > 1:
                mid = (lo + hi) // 2
                if beats(p[mid], v):
                    lo = mid
                else:
                    hi = mid
            p.insert(hi, v)
    return p


PATH = insertion_path()
assert sorted(PATH) == list(range(N))
assert all(beats(PATH[i], PATH[i + 1]) for i in range(N - 1))
ON_PATH = {(PATH[i], PATH[i + 1]) for i in range(N - 1)}

POS = {v: (math.cos(math.pi / 2 - 2 * math.pi * v / N), math.sin(math.pi / 2 - 2 * math.pi * v / N)) for v in range(N)}
R = 0.11

ALT = ("Six dots on a circle, numbered 0 to 5 clockwise from the top. Between each two dots there is one arrow, from "
       "the winner to the loser. Five arrows are thick and coloured; they form a path " + " to ".join(map(str, PATH))
       + " that visits every dot once.")


def short(p, q, r=R):
    dx, dy = q[0] - p[0], q[1] - p[1]
    d = math.hypot(dx, dy)
    return (p[0] + dx * r / d, p[1] + dy * r / d), (q[0] - dx * r / d, q[1] - dy * r / d)


@figure("d11-ogr-opening", size=(FULL, 2.4), alt=ALT)
def opening(c):
    for u in range(N):
        for v in range(N):
            if u != v and beats(u, v) and (u, v) not in ON_PATH:
                a, b = short(POS[u], POS[v])
                c.arrow(a, b, color=tint("ink", 0.45), width=0.6)
    for u, v in ON_PATH:
        a, b = short(POS[u], POS[v])
        c.arrow(a, b, color="accent", width=1.6)
    for v in range(N):
        c.point(POS[v], r=2.4)
        x, y = POS[v]
        c.label((1.22 * x, 1.22 * y), str(v), pos="center")
