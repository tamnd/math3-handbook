"""D5, Chapter 9, fig:rmc-butterfly. The fast transform for m = 3 as three layers of butterflies.

The input is the list (-1)^y(x) for the word y = 00011110 of x_1 x_2 + x_3. The program checks the output against the
direct sums.
"""

from mhb.figlib import FULL, figure

Y = [((x & 1) * (x >> 1 & 1) + (x >> 2)) % 2 for x in range(8)]
assert Y == [0, 0, 0, 1, 1, 1, 1, 0]
LISTS = [[1 - 2 * b for b in Y]]
for h in (1, 2, 4):
    F = LISTS[-1]
    LISTS.append([F[x] + F[x + h] if x & h == 0 else F[x - h] - F[x] for x in range(8)])
assert LISTS[-1] == [sum(LISTS[0][x] * (-1) ** bin(a & x).count("1") for x in range(8)) for a in range(8)]
assert LISTS[-1] == [0, 0, 0, 0, 4, 4, 4, -4]

ALT = ("Four columns of eight numbers, joined by lines. The first column is 1, 1, 1, -1, -1, -1, -1, 1. In the first "
       "layer the lines join entries at distance 1, in the second at distance 2 and in the third at distance 4. The last "
       "column is 0, 0, 0, 0, 4, 4, 4, -4.")

W, G = 4.2, 0.55


@figure("d5-rmc-butterfly", size=(FULL * 0.95, 2.9), alt=ALT)
def draw(c):
    for t, h in enumerate((1, 2, 4)):
        x0, x1 = t * W + G, (t + 1) * W - G
        for x in range(8):
            if x & h:
                continue
            c.segment((x0, -x), (x1, -x), color="muted", width=0.7)
            c.segment((x0, -x), (x1, -x - h), color="muted", width=0.7)
            c.segment((x0, -x - h), (x1, -x), color="muted", width=0.7)
            c.segment((x0, -x - h), (x1, -x - h), color="accent", width=0.9, dash="dashed")
    for t, F in enumerate(LISTS):
        for x, v in enumerate(F):
            c.label((t * W, -x), str(v), pos="center", size="footnotesize", gap=0)
    for x in range(8):
        b = "".join(str(x >> i & 1) for i in range(3))
        c.label((-1.6, -x), b, pos="center", size="scriptsize", gap=0, color="muted")
        c.label((3 * W + 1.6, -x), b, pos="center", size="scriptsize", gap=0, color="muted")
    c.label((-1.6, 1), "x", pos="center", size="scriptsize", gap=0)
    c.label((0, 1), "F(x)", pos="center", size="scriptsize", gap=0)
    c.label((3 * W, 1), "\\widehat{F}(a)", pos="center", size="scriptsize", gap=0)
    c.label((3 * W + 1.6, 1), "a", pos="center", size="scriptsize", gap=0)
    for t in range(3):
        c.label(((t + 0.5) * W, 1), f"x_{t + 1}", pos="center", size="scriptsize", gap=0)
