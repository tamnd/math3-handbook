"""D2, Chapter 5, fig:ptid-triple-product. Wright's map on the pair A = {7, 5, 4, 1}, B = {3, 0}.

Here |A| = 4 and |B| = 2, so k = 2, and the weight is 17 + 3 = 20. The method: the program removes the staircase
4, 3, 2, 1 from A, leaving alpha = 3 + 2 + 2, and the staircase 1, 0 from B, leaving beta = 2. It builds the
partition from a rectangle of 2 rows and 4 columns, beta to its right and the conjugate 3 + 3 + 1 of alpha below,
checks that it is 6 + 4 + 3 + 3 + 1 of 17 = 20 - k(k + 1)/2, and that the rectangle is the largest of its shape.
"""

from mhb.figlib import FULL, figure, style, tint

A, B = [7, 5, 4, 1], [3, 0]
a, b = len(A), len(B)
k = a - b
ALPHA = [A[i] - (a - i) for i in range(a)]
BETA = [B[i] - (b - 1 - i) for i in range(b)]
assert ALPHA == [3, 2, 2, 0] and BETA == [2, 0]


def conjugate(lam):
    return [sum(1 for x in lam if x >= j) for j in range(1, max(lam, default=0) + 1)]


LAM = [a + x for x in BETA] + conjugate(ALPHA)
assert LAM == [6, 4, 3, 3, 1] and sum(LAM) + k * (k + 1) // 2 == sum(A) + sum(B) == 20
assert LAM[b - 1] >= b + k and LAM[b] < b + 1 + k

ALT = ("Left: four rows of 7, 5, 4 and 1 squares for the set A, whose first 4, 3, 2 and 1 squares are grey and whose "
       "remaining squares are coloured; below, two rows of 3 and 0 squares for the set B, whose first square is grey "
       "and whose remaining 2 squares have a second colour. Right: a Ferrers diagram with rows 6, 4, 3, 3, 1 made of "
       "a 2 by 4 rectangle in a third colour, the 2 squares of B to its right, and the coloured squares of A turned "
       "into columns below it.")


def square(c, x, y, fill):
    c.polygon([(x, y), (x + 1, y), (x + 1, y - 1), (x, y - 1)], fill=fill, color="ink", width=style.CTRL)


@figure("d2-ptid-triple-product", size=(FULL, 2.5), alt=ALT)
def wright(c):
    for i, x in enumerate(A):
        for j in range(x):
            square(c, j, -i, tint("light", 0.3) if j < a - i else tint("series1", 0.45))
        c.label((-0.3, -i - 0.5), str(x), pos="left", size="footnotesize")
    for i, x in enumerate(B):
        for j in range(x):
            square(c, j, -5 - i, tint("light", 0.3) if j < b - 1 - i else tint("series2", 0.45))
        c.label((-0.3, -5 - i - 0.5), str(x), pos="left", size="footnotesize")
    c.label((3.5, 0.7), r"A", pos="center", size="footnotesize")
    c.label((3.5, -4.3), r"B", pos="center", size="footnotesize")
    c.arrow((8.5, -3), (11.5, -3), color="ink")
    c.label((10, -3), r"k = 2", pos="above", size="footnotesize")
    ox = 13
    for i, x in enumerate(LAM):
        for j in range(x):
            if i < b and j < a:
                fill = tint("series3", 0.45)
            elif i < b:
                fill = tint("series2", 0.45)
            else:
                fill = tint("series1", 0.45)
            square(c, ox + j, -i, fill)
    c.polygon([(ox, 0), (ox + a, 0), (ox + a, -b), (ox, -b)], color="ink", width=style.CURVE)
    c.label((ox + 3, 0.7), r"6 + 4 + 3 + 3 + 1", pos="center", size="footnotesize")
