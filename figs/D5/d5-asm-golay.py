"""D5, Chapter 11, fig:asm-golay. The test of the Assmus-Mattson theorem for the extended Golay code and t = 5.

The program lists the 4096 words of the code with the generator matrix [I | B] of Chapter 3, where B is a bordered
circulant matrix from the squares modulo 11. It checks the weights and that the code is self-dual, and it counts the
nonzero weights that are at most 24 - 5 = 19.
"""

from mhb.figlib import figure

SQUARES = {x * x % 11 for x in range(11)}
ROWS = [(1 << i) | sum(1 << (12 + j) for j in range(12) if (i == 0) != (j == 0) or (i > 0 and j > 0 and (j - i) % 11 in SQUARES))
        for i in range(12)]
assert all((a & b).bit_count() % 2 == 0 for a in ROWS for b in ROWS)
WORDS = [0]
for row in ROWS:
    WORDS += [w ^ row for w in WORDS]
COUNT = {}
for w in WORDS:
    COUNT[w.bit_count()] = COUNT.get(w.bit_count(), 0) + 1
assert COUNT == {0: 1, 8: 759, 12: 2576, 16: 759, 24: 1}
N, D, T = 24, 8, 5
INSIDE = [w for w in sorted(COUNT) if 0 < w <= N - T]
assert INSIDE == [8, 12, 16] and len(INSIDE) == D - T

ALT = ("Bars over the weights 0 to 24. The weights 0, 8, 12, 16 and 24 have 1, 759, 2576, 759 and 1 words. A dashed vertical "
       "line stands at n - t = 19. A brace below the axis holds the three weights 8, 12 and 16 and says s = 3 = d - t.")


@figure("d5-asm-golay", size=(5.0, 2.3), aspect="auto", alt=ALT)
def golay(c):
    c.segment((-1, 0), (25.2, 0), color="muted", width=0.6)
    for w, k in COUNT.items():
        h = k / 2576
        color = "accent" if w in INSIDE else "muted"
        c.polygon([(w - 0.45, 0), (w + 0.45, 0), (w + 0.45, max(h, 0.008)), (w - 0.45, max(h, 0.008))], color=color, width=0.6, fill=color)
        c.label((w, h), str(k), pos="above", size="footnotesize", gap=2)
    for w in range(0, 25, 4):
        c.label((w, 0), str(w), pos="below", size="footnotesize", gap=3)
    c.segment((19, 0), (19, 1.02), color="ink", width=0.8, dash="dashed")
    c.label((19, 1.0), "n - t = 19", pos="right", size="footnotesize", gap=4)
    c.brace((16.6, -0.17), (7.4, -0.17), "s = 3 = d - t", size="footnotesize")
