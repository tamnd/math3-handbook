"""S21, Chapter 8, fig:cnd-tree (03-cnd-product.md).

Two draws without replacement from 5 red and 3 blue counters. First stage 5/8 and 3/8; after red, 4/7 and 3/7;
after blue, 5/7 and 2/7. The leaves carry 20/56, 15/56, 15/56 and 6/56, which add up to 1.
"""
from fractions import Fraction as F

from mhb.figlib import FULL, figure

R, Bl = 5, 3
first = {"R": F(R, R + Bl), "B": F(Bl, R + Bl)}
second = {"R": {"R": F(R - 1, R + Bl - 1), "B": F(Bl, R + Bl - 1)},
          "B": {"R": F(R, R + Bl - 1), "B": F(Bl - 1, R + Bl - 1)}}
leaves = {a + b: first[a] * second[a][b] for a in "RB" for b in "RB"}
assert [leaves[k] * 56 for k in ("RR", "RB", "BR", "BB")] == [20, 15, 15, 6] and sum(leaves.values()) == 1


def fr(q):
    return rf"\tfrac{{{q.numerator}}}{{{q.denominator}}}"


@figure("s21-cnd-tree", size=(FULL * 0.7, 2.4), alt="A tree diagram that grows to the right. From the start, branches go to red with five eighths and to blue with three eighths. From red, branches go to red with four sevenths and to blue with three sevenths. From blue, branches go to red with five sevenths and to blue with two sevenths. The four leaves show RR 20 over 56, RB 15 over 56, BR 15 over 56 and BB 6 over 56.")
def tree(c):
    root = (0, 0)
    mid = {"R": (3, 1.5), "B": (3, -1.5)}
    ys = {"RR": 2.25, "RB": 0.75, "BR": -0.75, "BB": -2.25}
    c.point(root)
    for a in "RB":
        c.segment(root, mid[a])
        c.point(mid[a], r"\mathrm{" + a + "}", pos="above" if a == "R" else "below")
        c.label(((root[0] + mid[a][0]) / 2, (root[1] + mid[a][1]) / 2), fr(first[a]),
                pos="above left" if a == "R" else "below left", size="footnotesize")
        for b in "RB":
            leaf = (6, ys[a + b])
            c.segment(mid[a], leaf)
            c.point(leaf)
            c.label(((mid[a][0] + leaf[0]) / 2, (mid[a][1] + leaf[1]) / 2), fr(second[a][b]),
                    pos="above" if b == "R" else "below", size="footnotesize")
            c.label(leaf, r"\mathrm{" + a + b + r"}\colon\ " + rf"\tfrac{{{leaves[a + b] * 56}}}{{56}}",
                    pos="right", size="footnotesize")
    c.text((1.5, -2.7), "first", pos="center", size="footnotesize")
    c.text((4.5, -2.7), "second", pos="center", size="footnotesize")
