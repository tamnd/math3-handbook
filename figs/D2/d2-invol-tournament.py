"""D2, Chapter 1, fig:invol-tournament. A tournament on four players and its partner under the swap involution.

A tournament on [n] has one game for each pair of players, and an arrow from the winner to the loser. Its weight is
sgn(T) x_1^s_1 ... x_n^s_n, where s_k is the score (number of wins) of player k and sgn(T) is -1 to the number of
games that the smaller player wins. The involution finds the first pair u < v with s_u = s_v and exchanges the names u
and v. The method: the program builds the tournament with the 3-cycle 1 -> 2 -> 3 -> 1 and with 4 beating 1 and 3 and
losing to 2, computes the scores (1, 2, 1, 2) and the pair (u, v) = (1, 3), applies the swap, and checks that the
scores agree, that the signs are -1 and +1, and that the swap of the image gives the tournament back. The games whose
arrow turns are coloured: they are the three games of the 3-cycle.
"""

from itertools import combinations

from mhb.figlib import FULL, figure, style

N = 4
GAMES = {(1, 2), (2, 3), (3, 1), (4, 1), (4, 3), (2, 4)}   # (winner, loser)


def scores(t):
    return [sum((k, j) in t for j in range(1, N + 1)) for k in range(1, N + 1)]


def sign(t):
    return (-1) ** sum(a < b for a, b in t)


def swap(t):
    s = scores(t)
    for u, v in combinations(range(1, N + 1), 2):
        if s[u - 1] == s[v - 1]:
            def name(i):
                return v if i == u else u if i == v else i
            return {(name(a), name(b)) for a, b in t}, (u, v)
    return t, None


assert all(((a, b) in GAMES) != ((b, a) in GAMES) for a, b in combinations(range(1, N + 1), 2))
T2, UV = swap(GAMES)
assert UV == (1, 3) and scores(GAMES) == scores(T2) == [1, 2, 1, 2]
assert sign(GAMES) == -1 and sign(T2) == 1 and swap(T2)[0] == GAMES
TURNED = {frozenset(g) for g in GAMES if g not in T2}
assert TURNED == {frozenset({1, 2}), frozenset({2, 3}), frozenset({1, 3})}

POS = {1: (0, 1), 2: (1, 1), 3: (1, 0), 4: (0, 0)}
R = 0.13
ALT = ("Two tournaments on players 1 to 4, drawn as four circles at the corners of a square with an arrow from the "
       "winner to the loser of each game. Left: 1 beats 2, 2 beats 3, 3 beats 1, 4 beats 1 and 3, and 2 beats 4. "
       "Right: the same picture with the names 1 and 3 exchanged, so that the three arrows among 1, 2 and 3 point the "
       "other way. These three arrows are coloured. Both have the scores 1, 2, 1, 2; the left one has the sign minus "
       "and the right one plus.")


def draw(c, t, x0, signtext):
    for a, b in t:
        p, q = POS[a], POS[b]
        dx, dy = q[0] - p[0], q[1] - p[1]
        L = (dx * dx + dy * dy) ** 0.5
        ux, uy = dx / L, dy / L
        hot = frozenset({a, b}) in TURNED
        c.arrow((x0 + p[0] + ux * (R + 0.03), p[1] + uy * (R + 0.03)),
                (x0 + q[0] - ux * (R + 0.04), q[1] - uy * (R + 0.04)),
                color="accent" if hot else "ink", width=style.CURVE if hot else style.VECTOR)
    for k, (px, py) in POS.items():
        c.circle((x0 + px, py), R, color="ink", width=style.VECTOR, fill="white")
        c.label((x0 + px, py), str(k), pos="center", size="footnotesize")
    s = scores(t)
    mono = "".join(f"x_{k}" + (f"^{s[k - 1]}" if s[k - 1] > 1 else "") for k in range(1, N + 1) if s[k - 1])
    c.label((x0 + 0.5, -0.3), signtext + mono, pos="center", size="footnotesize")


@figure("d2-invol-tournament", size=(FULL * 0.8, 1.5), alt=ALT)
def tournament(c):
    draw(c, GAMES, 0.0, "-")
    draw(c, T2, 2.6, "+")
    c.arrow((1.35, 0.5), (2.25, 0.5), color="muted", width=style.VECTOR, both=True)
    c.text((1.8, 0.62), "swap 1 and 3", pos="above", size="footnotesize")
