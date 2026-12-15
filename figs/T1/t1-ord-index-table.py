"""T1, Chapter 2, fig:ord-index-table. The powers of 2 modulo 13 and the indices to the base 2.

The upper table lists k = 0, ..., 11 and the power 2^k mod 13. The lower table is the same list sorted by the
power: for a = 1, ..., 12 it gives the index ind_2(a), the k with 2^k = a. The two tables are inverse to each
other, as a table of powers and a table of logarithms are. The program computes both and checks this.
"""

from mhb.figlib import FULL, figure, tint

P, G = 13, 2
POW = [pow(G, k, P) for k in range(P - 1)]
IND = {a: POW.index(a) for a in range(1, P)}
assert POW == [1, 2, 4, 8, 3, 6, 12, 11, 9, 5, 10, 7]
assert [IND[a] for a in range(1, P)] == [0, 1, 4, 2, 9, 5, 11, 3, 8, 10, 7, 6]

ALT = ("Two tables. The upper one has the rows k from 0 to 11 and 2 to the k modulo 13: 1, 2, 4, 8, 3, 6, 12, 11, "
       "9, 5, 10, 7. The lower one has the rows a from 1 to 12 and the index of a to the base 2: 0, 1, 4, 2, 9, 5, "
       "11, 3, 8, 10, 7, 6.")


def row(c, y, head, vals, color, shade):
    w = 0.42
    c.label((0.2, y), head, pos="left", size="footnotesize")
    for i, v in enumerate(vals):
        x = 0.55 + i * w
        if shade:
            c.rounded_rect(x - w / 2 + 0.02, y - 0.12, x + w / 2 - 0.02, y + 0.12, 0.03, color=tint(color, 0.6),
                           width=0.2, fill=tint(color, 0.85))
        c.label((x, y), str(v), pos="center", size="footnotesize")


@figure("t1-ord-index-table", size=(FULL, 1.7), alt=ALT)
def tables(c):
    row(c, 0.0, r"k", list(range(P - 1)), "series1", False)
    row(c, -0.3, r"2^k \bmod 13", POW, "series1", True)
    row(c, -0.8, r"a", list(range(1, P)), "series2", False)
    row(c, -1.1, r"\operatorname{ind}_2(a)", [IND[a] for a in range(1, P)], "series2", True)
