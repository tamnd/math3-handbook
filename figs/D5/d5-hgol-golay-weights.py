"""D5, Chapter 3, fig:hgol-golay-weights. The weight distributions of the Golay codes G_23 and G_24 as bars.

The program builds the 4096 words of G_24 from [I | B], deletes the last position for G_23, and counts the weights. It
checks the counts of the table in the text. The two plots have the same scales.
"""

from collections import Counter

from mhb.figlib import FULL, figure

D = {0, 1, 3, 4, 5, 9}
WORDS = [0]
for i in range(12):
    row = 1 << (23 - i)
    for j in range(12):
        if (i == 0) != (j == 0) or (i > 0 and j > 0 and (j - i) % 11 in D):
            row |= 1 << (11 - j)
    WORDS += [w ^ row for w in WORDS]
W24 = Counter(bin(w).count("1") for w in WORDS)
W23 = Counter(bin(w >> 1).count("1") for w in WORDS)
assert W24 == {0: 1, 8: 759, 12: 2576, 16: 759, 24: 1}
assert W23 == {0: 1, 7: 253, 8: 506, 11: 1288, 12: 1288, 15: 506, 16: 253, 23: 1}

ALT = ("Two bar charts one above the other, over the weights 0 to 24. For the code of length 23 the bars are 1 at 0, "
       "253 at 7, 506 at 8, 1288 at 11, 1288 at 12, 506 at 15, 253 at 16 and 1 at 23. For the code of length 24 they "
       "are 1 at 0, 759 at 8, 2576 at 12, 759 at 16 and 1 at 24.")

SCALE = 4.2 / 2576


@figure("d5-hgol-golay-weights", size=(FULL, 3.4), alt=ALT)
def weights(c):
    for base, dist, name, col in ((6.6, W23, r"\mathcal{G}_{23}", "series1"), (0, W24, r"\mathcal{G}_{24}", "series2")):
        c.segment((-0.8, base), (24.8, base), color="muted", width=0.6)
        for w, a in dist.items():
            h = a * SCALE
            c.polygon([(w - 0.35, base), (w + 0.35, base), (w + 0.35, base + h), (w - 0.35, base + h)], color=col,
                      width=0.6, fill=col)
            c.label((w, base + h), str(a), pos="above", size="scriptsize", gap=2)
            c.label((w, base), str(w), pos="below", size="scriptsize", color="muted", gap=2)
        c.label((2.5, base + 2.2), name, pos="center", color=col)
