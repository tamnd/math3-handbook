"""D5, Chapter 3, fig:hgol-simplex. The eight words of the [7,3,4] simplex code and the table of their distances.

The words are the combinations of the rows of eq:hamming-matrix, in the order of a = 000, 100, 010, 110, 001, 101, 011,
111. The program checks that all distances of different words are 4.
"""

from mhb.figlib import FULL, figure, tint

WORDS = ["".join(str(bin(a & j).count("1") % 2) for j in range(1, 8)) for a in range(8)]
assert WORDS == ["0000000", "1010101", "0110011", "1100110", "0001111", "1011010", "0111100", "1101001"]
DIST = [[sum(x != y for x, y in zip(u, v)) for v in WORDS] for u in WORDS]
assert all(DIST[i][j] == (0 if i == j else 4) for i in range(8) for j in range(8))

ALT = ("At the left, eight rows of seven cells, one row for each codeword, with dark cells for the 1s. The first row is "
       "all white and every other row has four dark cells. At the right, an 8 by 8 table of distances with 0 on the "
       "diagonal and 4 everywhere else.")


@figure("d5-hgol-simplex", size=(FULL, 2.6), alt=ALT)
def simplex(c):
    for i, w in enumerate(WORDS):
        c.label((-0.3, 0.5 - i), w, pos="left", size="scriptsize")
        for j, b in enumerate(w):
            c.polygon([(j, -i), (j + 1, -i), (j + 1, 1 - i), (j, 1 - i)], color="muted", width=0.4,
                      fill="ink" if b == "1" else "white")
        for j, d in enumerate(DIST[i]):
            x = 11 + j
            c.polygon([(x, -i), (x + 1, -i), (x + 1, 1 - i), (x, 1 - i)], color="muted", width=0.4,
                      fill="white" if d else tint("accent", 0.75))
            c.label((x + 0.5, 0.5 - i), str(d), pos="center", size="scriptsize", gap=0)
    c.text((3.5, 1.2), "the codewords", pos="above", size="footnotesize")
    c.text((15, 1.2), "their distances", pos="above", size="footnotesize")
