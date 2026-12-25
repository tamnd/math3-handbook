"""D5, Chapter 9, fig:rmc-opening. The 64 words of RM(1, 5) as a grid of 64 rows of 32 cells.

The word in row a + 32 b has the letter a_1 x_1 + ... + a_5 x_5 + b at the point with the number x_1 + 2 x_2 + ... +
16 x_5. The program checks the weights and all distances.
"""

from mhb.figlib import FULL, figure

WORDS = [[(bin(a & x).count("1") + b) % 2 for x in range(32)] for b in range(2) for a in range(32)]
assert sorted(map(sum, WORDS)) == [0] + 62 * [16] + [32]
assert {sum(p != q for p, q in zip(u, v)) for u in WORDS for v in WORDS if u != v} == {16, 32}

ALT = ("A grid of 64 rows and 32 columns with dark cells for the letters 1. The first row is white and row 33 is dark. "
       "Every other row has 16 dark cells. The rows with the numbers 1, 2, 4, 8 and 16 are marked x1 to x5 at the left "
       "and show stripes of width 1, 2, 4, 8 and 16.")


@figure("d5-rmc-opening", size=(FULL * 0.75, 3.55), alt=ALT)
def draw(c):
    h = 0.5
    for i, w in enumerate(WORDS):
        y = -h * i - (0.8 if i >= 32 else 0)
        x = 0
        while x < 32:  # one rectangle for each run of letters 1
            e = x
            while e < 32 and w[e]:
                e += 1
            if e > x:
                c.polygon([(x, y), (e, y), (e, y - h), (x, y - h)], fill="ink", color="ink", width=0.1)
            x = e + 1
    for b in range(2):
        y = -b * (32 * h + 0.8)
        c.polygon([(0, y), (32, y), (32, y - 32 * h), (0, y - 32 * h)], color="muted", width=0.5)
    for i in range(5):
        y = -h * (2**i + 0.5)
        c.label((-2.0 if i == 1 else -0.4, y), f"x_{i + 1}", pos="left", size="scriptsize", gap=1, color="accent")
    c.label((-0.4, -16 * h - 8 * h), "a \\cdot x", pos="left", size="scriptsize", gap=1)
    c.label((-0.4, -48 * h - 0.8), "a \\cdot x + 1", pos="left", size="scriptsize", gap=1)
