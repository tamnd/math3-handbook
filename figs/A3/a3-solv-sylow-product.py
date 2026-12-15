"""A3, Chapter 10, fig:solv-sylow-product. A finite nilpotent group is the product of its Sylow subgroups.

The program forms G = Q_8 x (Z/3)^2 of order 72 as pairs (q, v) and computes the order of every element. It checks
that exactly 8 elements have order a power of 2 (the pairs (q, 0), one Sylow 2-subgroup) and exactly 9 have order a
power of 3 (the pairs (1, v), one Sylow 3-subgroup). So both Sylow subgroups are normal, and the grid of 8 rows and
9 columns lists every element once as a product of a 2-part and a 3-part.
"""

from mhb.figlib import FULL, figure

QN = ["1", "-1", "i", "-i", "j", "-j", "k", "-k"]
QORD = [1, 2, 4, 4, 4, 4, 4, 4]
V = [(a, b) for a in range(3) for b in range(3)]


def vord(v):
    return 1 if v == (0, 0) else 3


def lcm(a, b):
    from math import gcd
    return a * b // gcd(a, b)


ORDERS = {(q, v): lcm(QORD[q], vord(v)) for q in range(8) for v in V}
assert len(ORDERS) == 72
TWO = [x for x, n in ORDERS.items() if n in (1, 2, 4, 8)]
THREE = [x for x, n in ORDERS.items() if n in (1, 3, 9)]
assert sorted(TWO) == sorted((q, (0, 0)) for q in range(8))
assert sorted(THREE) == sorted((0, v) for v in V)
assert sum(1 for n in ORDERS.values() if n == 12) == 6 * 8

ALT = ("A grid of 8 rows by 9 columns, one dot for each of the 72 elements of Q_8 x (Z/3)^2. Rows are the elements "
       "of Q_8 and columns the elements of (Z/3)^2. The first column is shaded: it is the unique Sylow 2-subgroup "
       "Q_8. The first row is shaded in another colour: it is the unique Sylow 3-subgroup. Each dot is the product "
       "of the shaded dot in its row and the shaded dot in its column.")


@figure("a3-solv-sylow-product", size=(FULL, 3.4), alt=ALT)
def grid(c):
    w = 0.36
    top = 7 * w
    c.region([(-w / 2, -w / 2), (w / 2, -w / 2), (w / 2, top + w / 2), (-w / 2, top + w / 2)], color="series1",
             k=0.6)
    c.region([(-w / 2, top - w / 2), (8 * w + w / 2, top - w / 2), (8 * w + w / 2, top + w / 2),
              (-w / 2, top + w / 2)], color="series2", k=0.6)
    for r in range(8):
        for col in range(9):
            c.point((col * w, top - r * w), color="ink", r=1.2)
        c.label((-w / 2, top - r * w), QN[r], pos="left", size="scriptsize")
    for col, (a, b) in enumerate(V):
        c.label((col * w, top + w / 2), "%d%d" % (a, b), pos="above", size="scriptsize")
    c.label((9 * w, top - 3.5 * w), r"P_2 = Q_8 \times 0", pos="right", size="footnotesize", color="series1")
    c.label((9 * w, top - 4.5 * w), r"P_3 = 1 \times (\mathbb{Z}/3)^2", pos="right", size="footnotesize",
            color="series2")
    c.label((9 * w, top - 5.5 * w), r"G = P_2 \times P_3", pos="right", size="footnotesize")
