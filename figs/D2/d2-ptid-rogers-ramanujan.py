"""D2, Chapter 5, fig:ptid-rogers-ramanujan. The two families of partitions of 9 in the first Rogers-Ramanujan identity.

The method: the program lists the partitions of 9, keeps those whose parts differ by at least 2 and those whose parts
are 1 or 4 modulo 5, checks that each family has 5 members, and draws them in two rows.
"""

from mhb.figlib import FULL, figure, style, tint


def parts(n, top=None):
    top = n if top is None else top
    if n == 0:
        yield []
        return
    for a in range(min(n, top), 0, -1):
        for rest in parts(n - a, a):
            yield [a] + rest


GAPS = [lam for lam in parts(9) if all(lam[i] - lam[i + 1] >= 2 for i in range(len(lam) - 1))]
MOD5 = [lam for lam in parts(9) if all(a % 5 in (1, 4) for a in lam)]
assert GAPS == [[9], [8, 1], [7, 2], [6, 3], [5, 3, 1]]
assert MOD5 == [[9], [6, 1, 1, 1], [4, 4, 1], [4, 1, 1, 1, 1, 1], [1] * 9]

ALT = ("Two rows of five Ferrers diagrams of 9. Top row, in one colour: 9, 8 + 1, 7 + 2, 6 + 3 and 5 + 3 + 1, whose "
       "parts differ by at least 2. Bottom row, in another colour: 9, 6 + 1 + 1 + 1, 4 + 4 + 1, 4 + 1 + 1 + 1 + 1 + 1 "
       "and nine parts 1, whose parts are 1 or 4 modulo 5.")


def diagram(c, ox, oy, lam, colour, cell=1.0):
    for i, a in enumerate(lam):
        for j in range(a):
            x, y = ox + j * cell, oy - i * cell
            c.polygon([(x, y), (x + cell, y), (x + cell, y - cell), (x, y - cell)], fill=tint(colour, 0.5),
                      color="ink", width=style.CTRL)


@figure("d2-ptid-rogers-ramanujan", size=(FULL, 2.9), alt=ALT)
def rr(c):
    x = 0
    for lam in GAPS:
        diagram(c, x, 0, lam, "series1")
        x += lam[0] + 1.4
    x = 0
    for lam in MOD5:
        diagram(c, x, -4.2, lam, "series2")
        x += lam[0] + 1.4
    c.label((-0.4, -0.5), r"\text{gaps} \ge 2", pos="left", size="footnotesize", color="series1")
    c.label((-0.4, -4.7), r"\equiv \pm 1 \bmod 5", pos="left", size="footnotesize", color="series2")
