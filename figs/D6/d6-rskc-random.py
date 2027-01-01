"""D6, Chapter 6, fig:rskc-random. A random permutation of 2000 letters and the growth of the first row of P.

The program draws a random permutation w of 1, ..., 2000 with a fixed seed. The left panel shows the points
(i, w_i) and one longest increasing subsequence, found by patience sorting with links to the previous pile. The right
panel shows the length of the first row of P(w_1 ... w_t) for t = 1, ..., 2000, computed by row insertion of the whole
permutation, together with the curve 2 sqrt(t). The program checks that the chain is increasing, that its length is
the first row of P(w) (thm:rskc-schensted), that it is a longest increasing subsequence by a second count, and that
the insertion tableau is standard with 2000 cells.
"""

import bisect
import math
import random

from mhb.figlib import FULL, figure

N = 2000
SEED = 2027
rng = random.Random(SEED)
W = list(range(1, N + 1))
rng.shuffle(W)

# row insertion of the whole permutation, with the length of row 1 after each letter
rows, first = [], []
for x in W:
    for row in rows:
        c = bisect.bisect_right(row, x)
        if c == len(row):
            row.append(x)
            break
        row[c], x = x, row[c]
    else:
        rows.append([x])
    first.append(len(rows[0]))
assert sum(map(len, rows)) == N
assert all(rows[i][j] < rows[i + 1][j] for i in range(len(rows) - 1) for j in range(len(rows[i + 1])))
assert all(r[j] < r[j + 1] for r in rows for j in range(len(r) - 1))
assert all(first[t] - first[t - 1] in (0, 1) for t in range(1, N))

# patience sorting with links: tops[j] is the place of the top card of pile j
tops, link = [], [None] * N
for i, x in enumerate(W):
    j = bisect.bisect_left([W[p] for p in tops], x)
    link[i] = tops[j - 1] if j > 0 else None
    if j == len(tops):
        tops.append(i)
    else:
        tops[j] = i
chain = []
p = tops[-1]
while p is not None:
    chain.append(p)
    p = link[p]
chain.reverse()
L = len(chain)
assert all(a < b and W[a] < W[b] for a, b in zip(chain, chain[1:]))
assert L == len(rows[0]) == first[-1] == len(tops)
# a second count: the longest increasing subsequence by the lengths that end at each place, with a Fenwick tree
tree = [0] * (N + 1)
best = 0
for x in W:
    q, h = x - 1, 0
    while q > 0:
        h, q = max(h, tree[q]), q - (q & -q)
    h += 1
    best = max(best, h)
    q = x
    while q <= N:
        tree[q], q = max(tree[q], h), q + (q & -q)
assert best == L
assert 70 <= L < 2 * math.sqrt(N), L        # 2 sqrt(2000) is about 89.4

S = 2.4                 # side of the left panel
X0 = 3.1                # left edge of the right panel
WR, HR = 3.2, 2.4       # size of the right panel
YMAX = 100              # the top of the vertical scale of the right panel

ALT = (f"Two panels. Left: a square cloud of 2000 small gray dots, the points (i, w_i) of a random permutation. A "
       f"polyline of {L} darker dots climbs from the lower left corner to the upper right corner; it is a longest "
       f"increasing subsequence. Right: a graph over t from 0 to 2000 with the vertical scale from 0 to 100. A rising "
       f"step curve shows the length of row 1 of the insertion tableau after t letters; it ends at {L}. A dashed curve "
       f"2 sqrt t runs close to it and ends near 89, above the end of the step curve.")


@figure("d6-rskc-random", size=(FULL, 2.6), alt=ALT)
def random_permutation(c):
    c.polygon([(0, 0), (S, 0), (S, S), (0, S)], width=0.5, color="muted")
    c.scatter([((i + 0.5) / N * S, (w - 0.5) / N * S) for i, w in enumerate(W)], color="muted", r=0.6)
    pts = [((i + 0.5) / N * S, (W[i] - 0.5) / N * S) for i in chain]
    c.path(pts, color="accent", width=0.9)
    c.scatter(pts, color="accent", r=1.4)
    c.label((S / 2, -0.05), "i", pos="below", size="small")
    c.label((-0.05, S / 2), "w_i", pos="left", size="small")
    c.text((S / 2, S + 0.05), "a longest increasing subsequence", pos="above", size="small")

    def P(t, v):
        return (X0 + t / N * WR, v / YMAX * HR)

    c.path([P(0, 0), P(N, 0)], color="muted", width=0.5)
    c.path([P(0, 0), P(0, YMAX)], color="muted", width=0.5)
    for t in (0, 500, 1000, 1500, 2000):
        c.tick(P(t, 0), direction=(0, 1))
        c.label(P(t, 0), str(t), pos="below", size="scriptsize")
    for v in (0, 25, 50, 75, 100):
        c.tick(P(0, v), direction=(1, 0))
        c.label(P(0, v), str(v), pos="left", size="scriptsize")
    c.path([P(t, 2 * math.sqrt(t)) for t in range(0, N + 1, 10)], color="muted", width=0.9, dash="dashed")
    steps = [P(0, 0)]
    for t, v in enumerate(first, start=1):
        steps += [P(t - 1, v), P(t, v)]
    c.path(steps, color="accent", width=1.0)
    c.label(P(1380, 2 * math.sqrt(1380)), "2\\sqrt{t}", pos="above left", size="small", halo=True)
    c.label(P(1700, first[1699]), "\\lambda_1 \\text{ after } t \\text{ letters}", pos="below right", size="small",
            halo=True)
    c.label(P(N / 2, -12), "t", pos="below", size="small")
