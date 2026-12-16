"""A4, Chapter 5, fig:pring-coefficients. The product of polynomials as a convolution of coefficients.

The product (1 + 2x + 3x^2)(4 + 5x) is laid out as a table. The coefficients of the first factor run along the top
and those of the second factor down the side, and each cell holds the product of its row and its column. The cell
(i, j) belongs to x^(i + j), so the sums over the slanting bands i + j = k are the coefficients of the product. The
program builds the table, sums it by k, and checks the sums against the product of the two polynomials evaluated at
several points.
"""

from mhb.figlib import FULL, figure, tint

A = [1, 2, 3]       # 1 + 2x + 3x^2, constant term first
B = [4, 5]          # 4 + 5x
TABLE = [[a * b for a in A] for b in B]
PROD = [sum(TABLE[j][i] for j in range(len(B)) for i in range(len(A)) if i + j == k) for k in range(4)]
assert TABLE == [[4, 8, 12], [5, 10, 15]] and PROD == [4, 13, 22, 15]
for t in range(-3, 4):
    assert sum(a * t**i for i, a in enumerate(A)) * sum(b * t**j for j, b in enumerate(B)) == \
        sum(p * t**k for k, p in enumerate(PROD))

ALT = ("Left: a table with 1, 2, 3 along the top and 4, 5 down the side. The first row of cells holds 4, 8, 12 and "
       "the second holds 5, 10, 15. Slanting bands join the cells of equal total power: 4 alone, then 8 and 5, then "
       "12 and 10, then 15 alone. Right: a row of four cells for the product, 4, 13, 22 and 15, under the powers 1, "
       "x, x^2 and x^3.")

S = 0.7


@figure("a4-pring-coefficients", size=(FULL, 1.9), panels=2, ratios=(1.15, 1), alt=ALT)
def coefficients(left, right):
    for i, a in enumerate(A):
        left.label(((i + 0.5) * S, S * 0.3), str(a), pos="above", size="footnotesize", color="muted")
    for j, b in enumerate(B):
        left.label((-0.1, -(j + 0.5) * S), str(b), pos="left", size="footnotesize", color="muted")
    for j in range(len(B)):
        for i in range(len(A)):
            x, y = i * S, -(j + 1) * S
            shade = tint("accent", 0.25 if (i + j) % 2 == 0 else 0.5)
            left.path([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], closed=True, color="muted", width=0.4,
                      fill=shade)
            left.label((x + S / 2, y + S / 2), str(TABLE[j][i]), pos="center", size="footnotesize", gap=0)
    w, h = len(A), len(B)
    for k in range(1, w + h - 1):
        c = k + 0.5                      # the line x - y = c, in cells, runs between the bands i + j = k - 1 and k
        p = (min(c, w), min(c, w) - c)
        q = (max(c - h, 0), max(c - h, 0) - c)
        left.segment((p[0] * S, p[1] * S), (q[0] * S, q[1] * S), color="ink", width=0.5, dash="dashed")
    for k, v in enumerate(PROD):
        x = k * S
        right.path([(x, -S), (x + S, -S), (x + S, 0), (x, 0)], closed=True, color="muted", width=0.4,
                   fill=tint("accent", 0.25 if k % 2 == 0 else 0.5))
        right.label((x + S / 2, -S / 2), str(v), pos="center", size="footnotesize", gap=0)
        right.label((x + S / 2, 0.05), ["1", "x", "x^2", "x^3"][k], pos="above", size="footnotesize", color="muted")
    right.label((2 * S, -1.6 * S), "4 + 13x + 22x^2 + 15x^3", pos="center", size="footnotesize")
