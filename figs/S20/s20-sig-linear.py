"""S20, Chapter 6, fig:sig-linear (04-sig-known.md).

Five bars for the terms 3k + 2, k = 1..5 (one unit drawn 0.14 high). Each bar has a light base of height 2 and a dark
part of height 3k. The bases add up to 5 * 2 = 10, the dark parts to 3 * 15 = 45, and the bars to 55.
"""
from mhb.figlib import FULL, figure

H = 0.14
terms = [3 * k + 2 for k in range(1, 6)]
assert terms == [5, 8, 11, 14, 17] and sum(terms) == 55 == 5 * 2 + 3 * 15


@figure("s20-sig-linear", size=(FULL * 0.85, 2.3), alt="Five bars with the heights 5, 8, 11, 14 and 17. Each bar has a light base of height 2 and a dark top of height 3, 6, 9, 12 and 15. The bases make 10, the dark tops make 45, and all the bars make 55.")
def linear(c):
    for i, k in enumerate(range(1, 6)):
        x = 1.0 * i
        c.region([(x, 0), (x + 0.7, 0), (x + 0.7, 2 * H), (x, 2 * H)], color="accent", k=0.88, edge="ink",
                 width=0.5)
        c.region([(x, 2 * H), (x + 0.7, 2 * H), (x + 0.7, terms[i] * H), (x, terms[i] * H)], color="accent",
                 k=0.45, edge="ink", width=0.5)
        c.label((x + 0.35, terms[i] * H), str(terms[i]), pos="above", size="footnotesize")
        c.label((x + 0.35, 0), f"k = {k}", pos="below", size="footnotesize")
    c.text((5.2, 1.9), "dark: $3(1 + 2 + \\dots + 5) = 45$", pos="right", size="small")
    c.text((5.2, 1.2), "light: $5 \\cdot 2 = 10$", pos="right", size="small")
    c.text((5.2, 0.5), "all: $10 + 45 = 55$", pos="right", size="small")
