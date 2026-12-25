"""P5, Chapter 3, fig:shea-cover. A family of four sets in which each index occurs twice, with the terms of the chain rule.

The program builds the terms H(i | earlier indices of the set), and checks that each index lies in two sets and that the
condition in a set is always a part of the condition in the last row.
"""

from mhb.figlib import FULL, figure, tint

FAMILY = [(1, 2, 3), (1, 4), (2, 4), (3,)]
ALL = (1, 2, 3, 4)
assert all(sum(i in s for s in FAMILY) == 2 for i in ALL)


def before(s, i):
    return tuple(j for j in s if j < i)


def term(s, i):
    given = before(s, i)
    return f"H({i} \\mid {', '.join(map(str, given))})" if given else f"H({i})"


assert all(set(before(s, i)) <= set(before(ALL, i)) for s in FAMILY for i in s)
assert term(FAMILY[2], 4) == "H(4 \\mid 2)"

ALT = ("A table with a column for each index 1 to 4. The row of the set {1, 2, 3} holds H(1), H(2 | 1) and H(3 | 1, 2). "
       "The row of {1, 4} holds H(1) and H(4 | 1). The row of {2, 4} holds H(2) and H(4 | 2). The row of {3} holds H(3). "
       "The last row, for all four indices, holds H(1), H(2 | 1), H(3 | 1, 2) and H(4 | 1, 2, 3).")


@figure("p5-shea-cover", size=(FULL, 2.3), aspect="auto", alt=ALT)
def cover(c):
    rows = [(f"S_{j + 1} = \\{{{', '.join(map(str, s))}\\}}", s) for j, s in enumerate(FAMILY)] + [("[4]", ALL)]
    for i in ALL:
        c.label((i, 5.75), str(i), pos="center")
    for r, (name, s) in enumerate(rows):
        y = 5 - r if r < 4 else 0.7
        c.label((-0.05, y), name, pos="center", size="footnotesize")
        for i in s:
            c.polygon([(i - 0.46, y - 0.38), (i + 0.46, y - 0.38), (i + 0.46, y + 0.38), (i - 0.46, y + 0.38)],
                      fill=tint("accent", 0.75) if r < 4 else tint("ink", 0.88), color="ink", width=0.6)
            c.label((i, y), term(s, i), pos="center", size="footnotesize")
    c.segment((-0.6, 1.35), (4.5, 1.35), color="ink", width=0.8)
