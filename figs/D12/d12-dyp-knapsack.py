"""D12, Chapter 8, fig:dyp-knapsack. The knapsack table for five items and the capacity 10.

The items (weight, value) are (1, 4), (2, 9), (4, 5), (5, 3) and (6, 6). The program fills the table K[i][w] of
alg:dyp-knapsack, checks that K[5][10] = 19, that the walk back takes the items 1, 2 and 5, and that a search of
all 32 subsets finds no other set of value 19. It also checks that greedy by the ratio value/weight reaches only 18.
Each cell is shaded by its value, and the cells where the walk back takes an item are in the accent colour.
"""

from itertools import combinations

from mhb.figlib import FULL, figure, style, tint

ITEMS = [(1, 4), (2, 9), (4, 5), (5, 3), (6, 6)]
N, CAP = len(ITEMS), 10
K = [[0] * (CAP + 1) for _ in range(N + 1)]
for i in range(1, N + 1):
    wi, vi = ITEMS[i - 1]
    for w in range(CAP + 1):
        K[i][w] = K[i - 1][w]
        if wi <= w:
            K[i][w] = max(K[i][w], K[i - 1][w - wi] + vi)
TAKE, WALK, w = [], [], CAP
for i in range(N, 0, -1):
    WALK.append((i, w))
    if K[i][w] != K[i - 1][w]:
        TAKE.append((i, w))
        w -= ITEMS[i - 1][0]
CHOSEN = sorted(i for i, _ in TAKE)
assert K[N][CAP] == 19 and CHOSEN == [1, 2, 5]
best = [s for k in range(N + 1) for s in combinations(range(1, N + 1), k)
        if sum(ITEMS[i - 1][0] for i in s) <= CAP and sum(ITEMS[i - 1][1] for i in s) == 19]
assert best == [(1, 2, 5)]
g, load = [], 0
for i in sorted(range(1, N + 1), key=lambda i: -ITEMS[i - 1][1] / ITEMS[i - 1][0]):
    if load + ITEMS[i - 1][0] <= CAP:
        g.append(i)
        load += ITEMS[i - 1][0]
assert sum(ITEMS[i - 1][1] for i in g) == 18

ALT = ("A table with rows i = 0 to 5 and columns w = 0 to 10. Row i is labelled by the item with its weight and "
       "value: (1, 4), (2, 9), (4, 5), (5, 3), (6, 6). Each cell holds the best value of the first i items within the "
       "weight w, and darker cells hold larger values. The last row reads " + ", ".join(map(str, K[N])) +
       ". The cells (5, 10), (2, 4) and (1, 2), where the walk back takes an item, are in the accent colour.")

S = 0.4


@figure("d12-dyp-knapsack", size=(FULL, 2.4), alt=ALT)
def knapsack(c):
    top = K[N][CAP]
    take = set(TAKE)
    walk = set(WALK)
    for i in range(N + 1):
        for w in range(CAP + 1):
            x, y = w * S, -i * S
            fill = tint("ink", 1 - 0.45 * K[i][w] / top)
            if (i, w) in take:
                fill = tint("accent", 0.4)
            c.polygon([(x, y), (x + S, y), (x + S, y - S), (x, y - S)], color="muted", width=0.3, fill=fill)
            c.label((x + S / 2, y - S / 2), str(K[i][w]), pos="center", size="footnotesize")
        if i > 0:
            wi, vi = ITEMS[i - 1]
            c.text((-0.06, -i * S - S / 2), f"{i}: ({wi}, {vi})", pos="left", size="footnotesize")
    for w in range(CAP + 1):
        c.label((w * S + S / 2, 0.02), str(w), pos="above", size="scriptsize", color="muted")
    c.text((CAP * S / 2 + S / 2, 0.32), "capacity w", pos="above", size="footnotesize", color="muted")
    for i, w in WALK:   # the walk back: from (i, w) to the row above
        nw = w - ITEMS[i - 1][0] if (i, w) in take else w
        c.arrow((w * S + S / 2, -i * S - 0.08), (nw * S + S / 2, -(i - 1) * S - S + 0.08),
                color="accent", width=style.CTRL)
