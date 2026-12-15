"""S18, Chapter 6, fig:enum-tree (05-enum-series.md).

The tree of choices for (1 + 1/3)^3: at each of three brackets choose 1 (up) or 1/3 (down). The eight leaves show
the products; a column on the right groups them by the number k of factors 1/3.
"""
from fractions import Fraction as F
from itertools import product
from math import comb

from mhb.figlib import FULL, figure

T = F(1, 3)
leaves = list(product([1, T], repeat=3))
total = sum(a * b * c for a, b, c in leaves)
assert total == F(64, 27) and len(leaves) == 8
groups = {k: sum(1 for l in leaves if sum(1 for f in l if f == T) == k) for k in range(4)}
assert groups == {k: comb(3, k) for k in range(4)}
assert sum(comb(3, k) * T ** k for k in range(4)) == F(64, 27)


def tex(f):
    return "1" if f == 1 else r"\tfrac13"


@figure("s18-enum-tree", size=(FULL * 0.9, 2.6), aspect="auto", alt="A tree that starts at the left and splits three times, once for each bracket, into the choices 1 and one third. The eight leaves show the products, from 1 at the top to 1/27 at the bottom. On the right, four groups: no factor one third, 1 way, giving 1; one factor, 3 ways, giving 1; two factors, 3 ways, giving 1/3; three factors, 1 way, giving 1/27. The sum is 64/27.")
def fig(c):
    def y(level, i):
        n = 2 ** level
        return 7 * (1 - (i + 0.5) / n) + 0.0

    for level in range(3):
        for i in range(2 ** level):
            p = (level, y(level, i))
            for j, f in enumerate([1, T]):
                q = (level + 1, y(level + 1, 2 * i + j))
                c.segment(p, q, color="series1" if j == 0 else "series2", width=0.8)
                c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), tex(f), pos="above" if j == 0 else "below",
                        size="scriptsize", color="series1" if j == 0 else "series2")
    c.point((0, y(0, 0)))
    for i, l in enumerate(leaves):
        k = sum(1 for f in l if f == T)
        val = l[0] * l[1] * l[2]
        s = r"\cdot".join(tex(f) for f in l)
        v = "1" if val == 1 else rf"\tfrac{{1}}{{{val.denominator}}}"
        c.point((3, y(3, i)), r=1.3)
        c.label((3, y(3, i)), rf"{s} = {v}", pos="right", size="scriptsize")
        c.label((5.6, y(3, i)), rf"k = {k}", pos="center", size="scriptsize", color="muted")
    rows = [(0, "1", "1"), (1, "3", r"3 \cdot \tfrac13 = 1"), (2, "3", r"3 \cdot \tfrac19 = \tfrac13"),
            (3, "1", r"\tfrac{1}{27}")]
    for j, (k, ways, val) in enumerate(rows):
        c.label((6.3, 6.2 - 1.6 * j), rf"k = {k}:\ {ways}\ \text{{way{'s' if ways == '3' else ''}}},\ {val}",
                pos="right", size="scriptsize")
    c.label((6.3, 0.2), r"\text{sum } \tfrac{64}{27}", pos="right", size="scriptsize", color="ink")
