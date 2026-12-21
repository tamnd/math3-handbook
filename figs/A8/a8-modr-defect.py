"""A8, Chapter 11, fig:modr-defect. Which characters of S_5 have defect zero at p = 2, 3, 5.

The program takes the degrees 1, 1, 4, 4, 5, 5, 6 of the irreducible characters of S_5, checks that their squares
add up to 120 = 8 * 3 * 5, and marks a degree at p when the full power of p in 120 divides it. No degree is
divisible by 8, the degree 6 is the only one divisible by 3, and the two degrees 5 are divisible by 5.
"""

from mhb.figlib import FULL, figure, tint

DEGREES = [1, 1, 4, 4, 5, 5, 6]
ORDER = 120
assert sum(d * d for d in DEGREES) == ORDER


def ppart(n, p):
    q = 1
    while n % p == 0:
        n //= p
        q *= p
    return q


PP = {p: ppart(ORDER, p) for p in (2, 3, 5)}
assert PP == {2: 8, 3: 3, 5: 5}
MARK = {p: [d % PP[p] == 0 for d in DEGREES] for p in PP}
assert sum(MARK[2]) == 0 and MARK[3] == [False] * 6 + [True] and MARK[5] == [False] * 4 + [True, True, False]

ALT = ("A table with a column for each of the seven degrees 1, 1, 4, 4, 5, 5, 6 of the irreducible characters of "
       "S_5, and three rows for p = 2, 3, 5, labeled with the p-parts 8, 3, 5 of 120. A cell is filled when the "
       "p-part divides the degree: no cell in the row of p = 2, the cell of 6 in the row of p = 3, and the cells of "
       "the two degrees 5 in the row of p = 5.")


@figure("a8-modr-defect", size=(FULL, 1.8), alt=ALT)
def defect(c):
    c.view(-0.2, 13.2, -0.3, 4.1)
    w, h, x0 = 1.35, 0.75, 3.4
    c.text((1.4, 3.55), "degree", size="footnotesize")
    for i, d in enumerate(DEGREES):
        c.label((x0 + i * w + w / 2, 3.55), str(d), pos="center", size="footnotesize")
    for r, (p, col) in enumerate([(2, "series1"), (3, "series2"), (5, "series3")]):
        y = 2.3 - r * (h + 0.2)
        c.label((1.4, y + h / 2), f"p = {p},\\ |G|_p = {PP[p]}", pos="center", size="footnotesize")
        for i, m in enumerate(MARK[p]):
            x = x0 + i * w
            c.rounded_rect(x + 0.08, y, x + w - 0.08, y + h, 0.1, color=col if m else "light", width=0.6,
                           fill=tint(col, 0.6) if m else None)
