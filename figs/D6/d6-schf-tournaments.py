"""D6, Chapter 4, fig:schf-tournaments. The eight tournaments on three players and the eight tableaux of shape (2, 1).

The program lists the tournaments as choices of a winner for each game, and the semistandard tableaux of shape (2, 1)
with entries at most 3. It checks that there are eight of each, that the products of the winners and the products of
the entries form the same multiset, and it pairs each tournament with a tableau of the same product.
"""

from collections import Counter
from itertools import product
from math import cos, pi, sin

from mhb.figlib import FULL, figure, style

GAMES = [(1, 2), (1, 3), (2, 3)]
TOURNAMENTS = [tuple(w) for w in product(*GAMES)]
TABLEAUX = [(a, b, c) for a in range(1, 4) for b in range(a, 4) for c in range(a + 1, 4)]
assert len(TOURNAMENTS) == len(TABLEAUX) == 8


def weight(entries):
    return tuple(sorted(entries))


assert Counter(map(weight, TOURNAMENTS)) == Counter(weight(t) for t in TABLEAUX)
assert sum(weight(t) == (1, 2, 3) for t in TOURNAMENTS) == 2

# Pair each tableau, in the order of Section 1, with a tournament of the same product.
PAIRS, left = [], list(TOURNAMENTS)
for t in TABLEAUX:
    w = next(u for u in left if weight(u) == weight(t))
    left.remove(w)
    PAIRS.append((w, t))
assert not left and [t for _, t in PAIRS] == [(1, 1, 2), (1, 1, 3), (1, 2, 2), (1, 2, 3), (1, 3, 2), (1, 3, 3),
                                             (2, 2, 3), (2, 3, 3)]


def monomial(entries):
    c = Counter(entries)
    return " ".join(f"x_{i}" + (f"^{c[i]}" if c[i] > 1 else "") for i in sorted(c))


STEP, R, B = 0.66, 0.2, 0.2


def corner(v, cx, cy):
    a = pi / 2 + 2 * pi * (v - 1) / 3
    return cx + R * cos(a), cy + R * sin(a)


ALT = ("Two rows of eight pictures. Each top picture is a triangle on the players 1 at the top, 2 at the lower left "
       "and 3 at the lower right, with an arrow from the winner to the loser of each game. Below each one is its "
       "product, then a tableau of shape 2, 1. From left to right the products and tableaux are: x1 squared x2 with "
       "rows 1 1 and 2; x1 squared x3 with 1 1 and 3; x1 x2 squared with 1 2 and 2; x1 x2 x3 with 1 2 and 3; x1 x2 "
       "x3 with 1 3 and 2; x1 x3 squared with 1 3 and 3; x2 squared x3 with 2 2 and 3; x2 x3 squared with 2 3 and 3. "
       "The two tournaments with product x1 x2 x3 are the two cycles.")


@figure("d6-schf-tournaments", size=(FULL, 1.75), alt=ALT)
def tournaments(c):
    for k, (w, t) in enumerate(PAIRS):
        cx, cy = STEP * (k + 0.5), 0.0
        for v in (1, 2, 3):
            p = corner(v, cx, cy)
            c.point(p, color="ink", r=1.2)
            q = corner(v, cx, cy)
            c.label((cx + 1.55 * (q[0] - cx), cy + 1.55 * (q[1] - cy)), str(v), pos="center", size="scriptsize",
                    color="muted")
        for (i, j), win in zip(GAMES, w):
            lose = j if win == i else i
            p, q = corner(win, cx, cy), corner(lose, cx, cy)
            d = 0.05 / (2 * R * sin(pi / 3))
            c.arrow((p[0] + d * (q[0] - p[0]), p[1] + d * (q[1] - p[1])),
                    (q[0] - d * (q[0] - p[0]), q[1] - d * (q[1] - p[1])), color="accent", width=style.VECTOR)
        c.label((cx, -0.5), monomial(t), pos="center", size="scriptsize")
        a, b, e = t
        x0, y0 = cx - B, -0.72
        for (col, row, val) in ((0, 0, a), (1, 0, b), (0, 1, e)):
            x, y = x0 + col * B, y0 - row * B
            c.polygon([(x, y), (x + B, y), (x + B, y - B), (x, y - B)], width=0.6)
            c.label((x + B / 2, y - B / 2), str(val), pos="center", size="scriptsize")
