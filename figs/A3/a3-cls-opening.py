"""A3, Chapter 12, fig:cls-opening. The 28 groups of order at most 15.

Each row is an order n from 1 to 15, and each box in the row is one group of order n, up to isomorphism. Abelian
groups are in the first colour and the others in the second. The program checks the counts per order against the
sequence 1, 1, 1, 2, 1, 2, 1, 5, 2, 2, 1, 5, 1, 2, 1, and that the abelian groups of order n are as many as the
products of the numbers of partitions of the exponents of n.
"""

from mhb.figlib import FULL, figure, tint

Z = r"\mathbb{Z}/"
GROUPS = {
    1: [(Z + "1", True)], 2: [(Z + "2", True)], 3: [(Z + "3", True)],
    4: [(Z + "4", True), (Z + "2 \\times " + Z + "2", True)],
    5: [(Z + "5", True)],
    6: [(Z + "6", True), ("D_3", False)],
    7: [(Z + "7", True)],
    8: [(Z + "8", True), (Z + "4 \\times " + Z + "2", True), ("(" + Z + "2)^3", True), ("D_4", False),
        ("Q_8", False)],
    9: [(Z + "9", True), (Z + "3 \\times " + Z + "3", True)],
    10: [(Z + "10", True), ("D_5", False)],
    11: [(Z + "11", True)],
    12: [(Z + "12", True), (Z + "2 \\times " + Z + "6", True), ("A_4", False), ("D_6", False),
         (r"\mathrm{Dic}_3", False)],
    13: [(Z + "13", True)],
    14: [(Z + "14", True), ("D_7", False)],
    15: [(Z + "15", True)],
}
assert [len(GROUPS[n]) for n in range(1, 16)] == [1, 1, 1, 2, 1, 2, 1, 5, 2, 2, 1, 5, 1, 2, 1]
assert sum(len(v) for v in GROUPS.values()) == 28


def abelian_count(n):
    part = {0: 1, 1: 1, 2: 2, 3: 3}
    c, p = 1, 2
    while n > 1:
        a = 0
        while n % p == 0:
            n, a = n // p, a + 1
        c, p = c * part[a], p + 1
    return c


assert all(sum(1 for _, ab in GROUPS[n] if ab) == abelian_count(n) for n in GROUPS)

ALT = ("Fifteen rows, one for each order n from 1 to 15. Each row holds one box for each group of that order. The rows "
       "for primes hold one box, the cyclic group. Order 4, 6, 9, 10 and 14 hold two boxes; orders 8 and 12 hold five "
       "boxes each. Abelian groups are shaded in one colour and the others in a second colour. There are 28 boxes in "
       "all.")

W, H = 0.95, 0.2


@figure("a3-cls-opening", size=(FULL, 3.4), alt=ALT)
def opening(c):
    for n in range(1, 16):
        y = -n * 0.24
        c.label((-0.05, y), str(n), pos="left", size="footnotesize")
        for k, (name, ab) in enumerate(GROUPS[n]):
            x = k * (W + 0.08)
            col = "series1" if ab else "series2"
            c.rounded_rect(x, y - H / 2, x + W, y + H / 2, 0.04, color=col, width=0.5, fill=tint(col, 0.85))
            c.label((x + W / 2, y), name, pos="center", size="scriptsize")
    c.label((-0.05, -0.02), "n", pos="left", size="footnotesize")
