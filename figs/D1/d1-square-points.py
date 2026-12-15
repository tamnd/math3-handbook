"""D1, Chapter 4, fig:square-points. Ten points in a unit square: two of them lie in one of nine small squares.

The unit square is cut into nine squares of side 1/3 by dashed lines. Ten points lie in it; two of them share the
small square in the middle of the top row, which is shaded, and a segment joins them. The method: the program fixes
the ten points, puts each in its small square, checks that exactly one small square holds two points and that no
point lies on a cutting line, and checks that the two are at distance at most the diagonal sqrt(2)/3.
"""

from math import dist, sqrt

from mhb.figlib import FULL, figure, tint

N = 3
PTS = [(0.12, 0.2), (0.55, 0.08), (0.85, 0.25), (0.2, 0.5), (0.5, 0.58), (0.8, 0.45), (0.1, 0.9), (0.41, 0.73),
       (0.6, 0.93), (0.9, 0.78)]


def cell(p):
    return (int(p[0] * N), int(p[1] * N))


CELLS = [cell(p) for p in PTS]
SHARED = [q for q in set(CELLS) if CELLS.count(q) == 2]
assert len(PTS) == N * N + 1 and len(set(CELLS)) == N * N and SHARED == [(1, 2)]
assert all(abs(x * N - round(x * N)) > 0.05 for p in PTS for x in p)
PAIR = [p for p in PTS if cell(p) == SHARED[0]]
assert dist(*PAIR) <= sqrt(2) / N

ALT = ("A unit square cut into nine equal squares by two dashed vertical and two dashed horizontal lines. Ten dots "
       "lie in it, one in each of eight small squares and two in the middle square of the top row, which is "
       "shaded. A segment joins the two dots in the shaded square.")

S = 2.1


@figure("d1-square-points", size=(FULL * 0.5, 2.5), alt=ALT)
def square(c):
    i, j = SHARED[0]
    c.polygon([(i * S / N, j * S / N), ((i + 1) * S / N, j * S / N), ((i + 1) * S / N, (j + 1) * S / N),
               (i * S / N, (j + 1) * S / N)], color=None, fill=tint("accent", 0.85))
    c.polygon([(0, 0), (S, 0), (S, S), (0, S)], color="ink", width=0.8)
    for k in range(1, N):
        c.segment((k * S / N, 0), (k * S / N, S), color="muted", width=0.6, dash="dashed")
        c.segment((0, k * S / N), (S, k * S / N), color="muted", width=0.6, dash="dashed")
    c.segment((PAIR[0][0] * S, PAIR[0][1] * S), (PAIR[1][0] * S, PAIR[1][1] * S), color="accent", width=1.2)
    for p in PTS:
        c.point((p[0] * S, p[1] * S), r=2.4, color="accent" if p in PAIR else "ink")
    c.label((0, 0), "0", pos="below left", size="footnotesize")
    c.label((S, 0), "1", pos="below", size="footnotesize")
    c.label((0, S), "1", pos="left", size="footnotesize")
    for k, t in ((1, r"\tfrac13"), (2, r"\tfrac23")):
        c.label((k * S / N, 0), t, pos="below", size="footnotesize")
        c.label((0, k * S / N), t, pos="left", size="footnotesize")
