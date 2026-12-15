"""S20, Chapter 6, fig:sig-opening (index.md).

The squares k^2 for k = 1 to 20 as bars of width 1 (one unit of height is drawn 0.009 high). The bars for k = 1, 5,
10, 15 and 20 carry their heights 1, 25, 100, 225 and 400. The total of all heights is 2870.
"""
from mhb.figlib import FULL, figure

H = 0.009
sq = [k * k for k in range(1, 21)]
assert sq[0] == 1 and sq[-1] == 400 and sum(sq) == 2870 and len(sq) == 20
SHOW = (1, 5, 10, 15, 20)


@figure("s20-sig-opening", size=(FULL, 2.4), alt="Twenty bars that grow from left to right. The bar at the position k has the height k squared: 1, 4, 9 and so on up to 400. The bars at the positions 1, 5, 10, 15 and 20 are labelled with their heights 1, 25, 100, 225 and 400. In the top left corner is the sum of k squared from k = 1 to 20.")
def opening(c):
    for k in range(1, 21):
        x = k - 1
        top = sq[k - 1] * H
        c.region([(x + 0.1, 0), (x + 0.9, 0), (x + 0.9, top), (x + 0.1, top)], color="accent",
                 k=0.45 if k in SHOW else 0.75, edge="ink", width=0.5)
        if k in SHOW:
            c.label((x + 0.5, 0), str(k), pos="below", size="footnotesize")
            c.label((x + 0.5, top), str(sq[k - 1]), pos="above", size="footnotesize")
    c.segment((-0.3, 0), (20.3, 0), color="ink")
    c.label((0.2, 3.0), r"\displaystyle\sum_{k=1}^{20} k^2 = 1 + 4 + 9 + \dots + 400", pos="right", size="normalsize")
