"""G14, Chapter 8, fig:cohb-ranks. The ranks of two maps at a general and at a special point, as parts of bars.

The bar of K^i has k_i cells: the rank of the map that arrives, the number h^i, and the rank of the map that leaves.
"""

from mhb.figlib import FULL, figure

K = (3, 4, 2)
RANKS = {"y": (2, 1), "y_0": (1, 1)}


def numbers(r):
    return [K[i] - (r[i] if i < 2 else 0) - (r[i - 1] if i else 0) for i in range(3)]


H = {y: numbers(r) for y, r in RANKS.items()}
assert H == {"y": [1, 1, 1], "y_0": [2, 2, 1]}
assert len({h[0] - h[1] + h[2] for h in H.values()}) == 1

ALT = ("Two groups of three bars for K^0, K^1 and K^2 with 3, 4 and 2 cells. At the general point y the ranks are 2 "
       "and 1, and one cell is left in each bar. At the special point y_0 the first rank is 1. Two cells are left in "
       "the bars of K^0 and K^1, and one cell in the bar of K^2.")
DX, W, U, GAP = 2.0, 0.42, 0.62, 7.0


@figure("g14-cohb-ranks", size=(FULL, 2.5), alt=ALT)
def ranks(c):
    for g, (y, r) in enumerate(RANKS.items()):
        x0 = g * GAP
        for i in range(3):
            x = x0 + i * DX
            arrive, leave = (r[i - 1] if i else 0), (r[i] if i < 2 else 0)
            free = K[i] - arrive - leave
            cells = [(j, j + 1, f"series{i}", 0.45) for j in range(arrive)]
            cells += [(arrive, arrive + free, "muted", 0.96)]
            cells += [(j, j + 1, f"series{i + 1}", 0.45) for j in range(arrive + free, K[i])]
            for a, b, color, k in cells:
                c.region([(x - W, a * U), (x + W, a * U), (x + W, b * U), (x - W, b * U)], color=color, k=k, edge="ink",
                         width=0.6)
            c.label((x, (arrive + free / 2) * U), f"h^{i} = {free}", pos="center", size="footnotesize")
            c.label((x, -0.12), f"K^{i}", pos="below", size="small")
            if i < 2:
                a, b = (x + W, (K[i] - leave) * U), (x + W, K[i] * U)
                u, v = (x + DX - W, 0), (x + DX - W, leave * U)
                c.region([a, u, v, b], color=f"series{i + 1}", k=0.85)
        c.label((x0 + DX, 4 * U + 0.2), r"\text{at } " + y, pos="above", size="small")
