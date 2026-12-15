"""D11, Chapter 12, fig:cgt-mex. A game given by its graph, with the Grundy value at each position.

A token sits on a vertex, and a move slides it along an arrow, downwards. The player who cannot move loses. The value
of a vertex is the mex of the values at the ends of its arrows: the two vertices with no arrow have value 0, and the
top vertex has the arrows to values 3, 1 and 0, so its value is 2. The positions of value 0, shaded, are the
P-positions. The method: the program computes the values from the bottom up and checks them, and checks by a search of
the game that the P-positions are the vertices of value 0.
"""

from functools import lru_cache

from mhb.figlib import FULL, figure, tint

POS = {"a": (0, 0), "b": (2, 0), "c": (1, 1), "d": (3, 1), "e": (0, 2), "f": (2, 2), "g": (4, 2), "h": (1, 3),
       "i": (3, 3), "j": (2, 4)}
MOVES = {"a": "", "b": "", "c": "ab", "d": "b", "e": "ac", "f": "cd", "g": "db", "h": "efc", "i": "fg", "j": "hif"}


def mex(s):
    m = 0
    while m in s:
        m += 1
    return m


@lru_cache(None)
def g(v):
    return mex({g(w) for w in MOVES[v]})


@lru_cache(None)
def wins(v):
    return any(not wins(w) for w in MOVES[v])


VAL = {v: g(v) for v in POS}
assert VAL == {"a": 0, "b": 0, "c": 1, "d": 1, "e": 2, "f": 0, "g": 2, "h": 3, "i": 1, "j": 2}
assert all(wins(v) == (VAL[v] != 0) for v in POS)

ALT = ("A graph of ten vertices in five levels with arrows pointing down. Each vertex shows a number: from the bottom, "
       "0 and 0; then 1 and 1; then 2, 0 and 2; then 3 and 1; and 2 at the top. The three vertices with 0 are shaded.")


@figure("d11-cgt-mex", size=(FULL, 2.4), alt=ALT)
def mexfig(c):
    s = 0.62
    r = 0.17
    for v, ws in MOVES.items():
        for w in ws:
            (x1, y1), (x2, y2) = POS[v], POS[w]
            dx, dy = (x2 - x1) * s, (y2 - y1) * s
            d = (dx * dx + dy * dy) ** 0.5
            c.path([(x1 * s + r * dx / d, y1 * s + r * dy / d), (x2 * s - r * dx / d, y2 * s - r * dy / d)],
                   arrow="->", color="muted", width=0.6)
    for v, (x, y) in POS.items():
        c.circle((x * s, y * s), r, color="ink", width=0.6, fill=tint("accent", 0.55) if VAL[v] == 0 else "white")
        c.label((x * s, y * s), str(VAL[v]), pos="center", size="scriptsize")
