"""D5, Chapter 7, fig:rsb-interleave. A burst of 8 letters in 8 interleaved codewords of length 15.

The letter j of the word i is sent at the position 8 j + i. The program places the burst and checks that each word has
one wrong letter.
"""

from mhb.figlib import FULL, figure

DEPTH, N, START = 8, 15, 8 * 6 + 3
BURST = [divmod(p, DEPTH) for p in range(START, START + 8)]
assert sorted(i for _, i in BURST) == list(range(DEPTH))

ALT = ("Above, a table with 8 rows, the codewords 0 to 7, and 15 columns. Arrows show that the letters are read down the "
       "columns. Filled cells: rows 3 to 7 in column 6 and rows 0 to 2 in column 7, one in each row. Below, the strip of "
       "120 letters in the order of sending, with the 8 letters 51 to 58 filled as one block.")


@figure("d5-rsb-interleave", size=(FULL, 2.75), alt=ALT)
def draw(c):
    h = 0.5
    for j in range(N):
        c.label((j + 0.5, 0.3), str(j), pos="center", size="scriptsize", gap=0, color="muted")
        for i in range(DEPTH):
            p = [(j, -i * h), (j + 1, -i * h), (j + 1, -(i + 1) * h), (j, -(i + 1) * h)]
            if (j, i) in BURST:
                c.region(p, color="accent", k=0)
            c.polygon(p, color="muted", width=0.5)
    for i in range(DEPTH):
        c.label((-0.4, -(i + 0.5) * h), str(i), pos="center", size="scriptsize", gap=0, color="muted")
    for j in range(3):
        c.arrow((j + 0.5, -0.15), (j + 0.5, -DEPTH * h + 0.15), color="ink", width=0.7)
    y, u = -DEPTH * h - 0.6, 1 / DEPTH
    c.region([(START * u, y), ((START + 8) * u, y), ((START + 8) * u, y - 0.45), (START * u, y - 0.45)],
             color="accent", k=0)
    for j in range(N):
        c.polygon([(j, y), (j + 1, y), (j + 1, y - 0.45), (j, y - 0.45)], color="muted", width=0.5)
    c.label((0, y - 0.75), "0", pos="center", size="scriptsize", gap=0, color="muted")
    c.label((N, y - 0.75), str(DEPTH * N - 1), pos="center", size="scriptsize", gap=0, color="muted")
