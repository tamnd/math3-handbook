"""D14, Chapter 5, fig:bppr-mixing. The Gabber-Galil graph on 25 pairs: edges inside a block and edges that leave it.

The program makes the adjacency matrix of def:bppr-gabber-galil for n = 5 and counts e(S, S) and e(S, V - S) for the block
S of the nine pairs with entries 0, 1 and 2.
"""

from collections import Counter

from mhb.figlib import FULL, figure, tint

N = 5
V = [(x, y) for x in range(N) for y in range(N)]


def neighbours(x, y):
    for k in (2 * y, -2 * y, 2 * y + 1, -2 * y - 1):
        yield (x + k) % N, y
    for k in (2 * x, -2 * x, 2 * x + 1, -2 * x - 1):
        yield x, (y + k) % N


A = Counter((v, w) for v in V for w in neighbours(*v))
assert all(A[v, w] == A[w, v] for v in V for w in V)
S = [(x, y) for x, y in V if x < 3 and y < 3]
REST = [v for v in V if v not in S]
INSIDE, LEAVE = sum(A[v, w] for v in S for w in S), sum(A[v, w] for v in S for w in REST)
assert INSIDE == 48 and LEAVE == 24 and INSIDE + LEAVE == 8 * len(S)

ALT = ("Twice a square of five by five points, with the block of nine points at the lower left shaded. In the "
       "left picture arcs join points of the block in rows and columns, and small rings with the numbers 2 and 4"
       " are at eight of the nine points. In the right picture lines go from points of the block to points "
       "outside, to the right and upward.")


def arc(c, p, q, bend, **kw):
    """A parabola from p to q whose middle is `bend` away from the segment."""
    (x0, y0), (x1, y1) = p, q
    n = 24
    size = ((x1 - x0)**2 + (y1 - y0)**2)**0.5
    ux, uy = -(y1 - y0) / size, (x1 - x0) / size
    c.path([(x0 + (x1 - x0) * s / n + ux * bend * 4 * s / n * (1 - s / n),
             y0 + (y1 - y0) * s / n + uy * bend * 4 * s / n * (1 - s / n)) for s in range(n + 1)], **kw)


@figure("d14-bppr-mixing", size=(FULL, 2.6), panels=2, alt=ALT)
def mixing(*panels):
    for c, other in zip(panels, (S, REST)):
        c.region([(-0.4, -0.45), (2.45, -0.45), (2.45, 2.4), (-0.4, 2.4)], k=0.85)
        for v in S:
            for w in other:
                if A[v, w] and (v < w or other is REST) and v != w:
                    long = abs(v[0] - w[0]) + abs(v[1] - w[1])
                    m = A[v, w]
                    assert m in (1, 2)
                    side = -1 if v[1] == w[1] else 1       # rows bend down, columns bend to the left
                    if 4 in w and 0 not in w:              # arcs that would cross another arc of their row or column
                        side = -side
                    bend = 0.0 if long == 1 else 0.05 + 0.12 * long
                    arc(c, v, w, side * bend, color="accent", width=0.8 if m == 1 else 2.2)
        if other is S:
            for x, y in S:
                if m := A[(x, y), (x, y)]:
                    c.circle((x + 0.13, y + 0.13), 0.13, color="ink", width=0.7)
                    c.label((x + 0.3, y + 0.24), str(m), pos="center", size="scriptsize")
        for v in V:
            c.point(v, r=1.9 if v in S else 1.4)
        for k in range(N):
            c.label((k, -0.45), str(k), pos="below", size="footnotesize")
            c.label((-0.45, k), str(k), pos="left", size="footnotesize")
