"""F9, Chapter 1, fig:absm-codes. The relation "is an element of" on the 16 elements of V_4, by their codes."""

from mhb.figlib import FULL, figure

EDGES = [(m, n) for n in range(16) for m in range(4) if n >> m & 1]


def rank(n):
    return max((rank(m) + 1 for m in range(4) if n >> m & 1), default=0)


assert len(EDGES) == 32 and all(rank(m) < rank(n) for m, n in EDGES)
ROWS = {r: [n for n in range(16) if rank(n) == r] for r in range(4)}
assert ROWS == {0: [0], 1: [1], 2: [2, 3], 3: list(range(4, 16))}
SHOWN = 13
assert [m for m, n in EDGES if n == SHOWN] == [0, 2, 3]
X = {0: 5.5, 1: 3.6, 2: 2.0, 3: 7.6, **{n: 1.0 * (n - 4) for n in range(4, 16)}}
Y = [0.0, 0.9, 1.9, 4.5]
R = 0.24

ALT = ("Four rows of circles with the codes. The rows are the ranks: 0 at the bottom, then 1, then 2 and 3, and at the "
       "top the codes 4 to 15. Thirty-two arrows go upward: from 0 to the odd codes, from 1 to 2, 3, 6, 7, 10, 11, 14 "
       "and 15, from 2 to 4 to 7 and 12 to 15, and from 3 to 8 to 15. The three arrows into 13, from 0, 2 and 3, are "
       "in colour.")


@figure("f9-absm-codes", size=(FULL * 0.95, 2.85), alt=ALT)
def codes(c):
    def pos(n):
        return X[n], Y[rank(n)]

    for m, n in sorted(EDGES, key=lambda e: e[1] == SHOWN):
        (x0, y0), (x1, y1) = pos(m), pos(n)
        d = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
        u, v = (x1 - x0) / d, (y1 - y0) / d
        hot = n == SHOWN
        c.arrow((x0 + R * u, y0 + R * v), (x1 - R * u, y1 - R * v), color="accent" if hot else "muted",
                width=1.0 if hot else 0.45)
    for n in range(16):
        c.circle(pos(n), R, color="accent" if n == SHOWN else "ink", width=0.7, fill="white")
        c.label(pos(n), str(n), pos="center", size="scriptsize", color="accent" if n == SHOWN else "ink")
    for r, y in enumerate(Y):
        c.text((-1.0, y), f"rank {r}", pos="left", size="scriptsize", color="muted")
