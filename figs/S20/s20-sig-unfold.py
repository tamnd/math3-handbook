"""S20, Chapter 6, fig:sig-unfold (01-sig-symbol.md).

Three rows for sum_{k=3}^{7} k^2. The top row has the values 3 to 7 of the index, the middle row the terms 9, 16,
25, 36, 49 (an arrow k -> k^2 between them), and a brace under the terms carries the sum 135.
"""
from mhb.figlib import FULL, figure

ks = list(range(3, 8))
terms = [k * k for k in ks]
assert terms == [9, 16, 25, 36, 49] and sum(terms) == 135


@figure("s20-sig-unfold", size=(FULL * 0.85, 2.0), alt="Three rows. The top row is the index k with the values 3, 4, 5, 6 and 7. Arrows go down from each value to its term in the middle row: 9, 16, 25, 36 and 49. A brace under the middle row says the five terms add up to 135.")
def unfold(c):
    c.text((-1.4, 1.5), "index $k$", pos="center", size="small")
    c.text((-1.4, 0.0), "term $k^2$", pos="center", size="small")
    for i, k in enumerate(ks):
        x = 1.2 * i
        c.label((x, 1.5), str(k), pos="center")
        c.arrow((x, 1.2), (x, 0.3), color="muted")
        c.region([(x - 0.4, -0.25), (x + 0.4, -0.25), (x + 0.4, 0.25), (x - 0.4, 0.25)], color="accent", k=0.8,
                 edge="ink", width=0.5)
        c.label((x, 0), str(terms[i]), pos="center")
        if i < 4:
            c.label((x + 0.6, 0), "+", pos="center")
    c.brace((4 * 1.2 + 0.4, -0.4), (-0.4, -0.4), "9 + 16 + 25 + 36 + 49 = 135", size="small")
