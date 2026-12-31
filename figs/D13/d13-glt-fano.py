"""D13, Chapter 9, fig:glt-fano. The lattice of flats of the Fano matroid. The points 1, ..., 7 are the columns
100, 010, 001, 110, 101, 011, 111 of the matrix of def:mtd-fano. Checked: the lines are the triples {u, v, u + v}
over F_2; there are 7 of them; each point lies on 3 lines and each line has 3 points; the covers are 7 + 21 + 7."""

from itertools import combinations

from mhb.figlib import figure

VEC = {1: 0b100, 2: 0b010, 3: 0b001, 4: 0b110, 5: 0b101, 6: 0b011, 7: 0b111}
LINES = sorted({tuple(sorted((a, b, c))) for a, b in combinations(VEC, 2) for c in VEC
                if c not in (a, b) and VEC[a] ^ VEC[b] == VEC[c]})
assert LINES == [(1, 2, 4), (1, 3, 5), (1, 6, 7), (2, 3, 6), (2, 5, 7), (3, 4, 7), (4, 5, 6)]
assert all(sum(1 for L in LINES if p in L) == 3 for p in VEC)
COVERS = [(p, L) for L in LINES for p in L]
assert len(COVERS) == 21

DX, DY, D = 0.7, 0.85, 0.13


def xs(n):
    return [(i - (n - 1) / 2) * DX for i in range(n)]


ALT = ("The Hasse diagram of the lattice of flats of the Fano matroid, in four rows. Bottom: the empty set. Second "
       "row: the seven points 1 to 7. Third row: the seven lines 124, 135, 167, 236, 257, 347 and 456. Top: the "
       "whole set E. Lines of the diagram join the empty set to each point, each point to the three lines through "
       "it, and each line to E.")


@figure("d13-glt-fano", size=(5.3, 2.7), aspect="equal", alt=ALT)
def fano(c):
    P = {p: (x, DY) for p, x in zip(VEC, xs(7))}
    Q = {L: (x, 2 * DY) for L, x in zip(LINES, xs(7))}
    bot, top = (0.0, 0.0), (0.0, 3 * DY)

    def edge(a, b):
        c.segment((a[0], a[1] + D), (b[0], b[1] - D), color="muted", width=0.5)
    for p in VEC:
        edge(bot, P[p])
    for p, L in COVERS:
        edge(P[p], Q[L])
    for L in LINES:
        edge(Q[L], top)
    c.label(bot, r"\emptyset", pos="center", size="footnotesize")
    c.label(top, "E", pos="center", size="footnotesize")
    for p in VEC:
        c.label(P[p], str(p), pos="center", size="footnotesize")
    for L in LINES:
        c.label(Q[L], "".join(map(str, L)), pos="center", size="footnotesize")
