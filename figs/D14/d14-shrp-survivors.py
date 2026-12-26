"""D14, Chapter 7, fig:shrp-survivors. A set of seven words of length 6, cut by one, two and three equations modulo 2.

The program counts the words that fulfil the equations, and the words of the set among them.
"""

from mhb.figlib import FULL, figure, tint

S = [3, 12, 21, 26, 38, 49, 60]
EQ = [(0b110100, 0), (0b011000, 0), (0b001100, 0)]   # a mask a and a bit b: the sum of the bits of y under a is b


def good(y, k):
    return all((y & a).bit_count() % 2 == b for a, b in EQ[:k])


SPACE = [[y for y in range(64) if good(y, k)] for k in range(4)]
LEFT = [[y for y in S if good(y, k)] for k in range(4)]
assert [len(s) for s in SPACE] == [64, 32, 16, 8]
assert [len(s) for s in LEFT] == [7, 4, 2, 1]

ALT = ("Four square boards with 8 by 8 squares, one square for each word of length 6. Seven squares have a dot in all four boards. In the "
       "first board all squares are shaded, in the second 32, in the third 16 and in the fourth 8. The dots on shaded "
       "squares are large and coloured, and there are 7, 4, 2 and 1 of them. The other dots are small and grey. Under the boards "
       "stand the numbers of equations 0, 1, 2 and 3.")


@figure("d14-shrp-survivors", size=(FULL, 1.6), alt=ALT)
def survivors(c):
    for k in range(4):
        x0 = 9.6 * k
        for y in SPACE[k]:
            x, z = x0 + (y >> 3), 7 - (y & 7)
            c.polygon([(x, z), (x + 1, z), (x + 1, z + 1), (x, z + 1)], fill=tint("accent", 0.8), color=None)
        for i in range(9):
            c.segment((x0 + i, 0), (x0 + i, 8), color="light", width=0.5)
            c.segment((x0, i), (x0 + 8, i), color="light", width=0.5)
        for y in S:
            on = y in LEFT[k]
            c.point((x0 + (y >> 3) + 0.5, 7.5 - (y & 7)), color="accent" if on else "muted", r=2.6 if on else 1.2)
        c.label((x0 + 4, -0.9), f"k = {k}", pos="center", size="footnotesize")
    c.view(-0.2, 37.0, -1.5, 8.2)
