"""A8, Chapter 9, fig:ytab-dominance-tabloids. The dominance order on the tabloids of shape (2, 2).

The program lists the six tabloids of shape (2, 2) by their top rows. It computes m_ik, the number of entries <= k in
the first i rows, and orders the tabloids by s >= t when m_ik(s) >= m_ik(t) for all i and k. It finds the covers and
checks that the order is 12 > 13 > 14, 23 > 24 > 34 on the top rows, with 14 and 23 not comparable.
"""

import itertools

from mhb.figlib import FULL, figure

TOPS = [frozenset(s) for s in itertools.combinations(range(1, 5), 2)]


def m(top, i, k):
    rows = [top, frozenset(range(1, 5)) - top]
    return sum(1 for r in rows[:i] for a in r if a <= k)


def geq(s, t):
    return all(m(s, i, k) >= m(t, i, k) for i in (1, 2) for k in range(1, 5))


LESS = {(s, t) for s in TOPS for t in TOPS if s != t and geq(s, t)}
COVERS = {(s, t) for (s, t) in LESS if not any((s, u) in LESS and (u, t) in LESS for u in TOPS)}


def name(top):
    return "".join(str(a) for a in sorted(top))


assert {(name(s), name(t)) for s, t in COVERS} == {("12", "13"), ("13", "14"), ("13", "23"), ("14", "24"),
                                                   ("23", "24"), ("24", "34")}
assert (frozenset({1, 4}), frozenset({2, 3})) not in LESS and (frozenset({2, 3}), frozenset({1, 4})) not in LESS

POS = {"12": (0, 5), "13": (0, 4), "14": (-1.2, 3), "23": (1.2, 3), "24": (0, 2), "34": (0, 1)}
SC = 1.05

ALT = ("A vertical diagram of six tabloids of shape 2 2, each written as two rows of two numbers. From top to bottom: "
       "1 2 over 3 4; 1 3 over 2 4; then side by side 1 4 over 2 3 and 2 3 over 1 4; then 2 4 over 1 3; and 3 4 over "
       "1 2 at the bottom. Lines join each tabloid to the ones just below it.")


@figure("a8-ytab-dominance-tabloids", size=(FULL, 3.4), alt=ALT)
def dominance(c):
    w, h = 0.7, 0.24
    for s, t in COVERS:
        (x0, y0), (x1, y1) = POS[name(s)], POS[name(t)]
        c.segment((x0, y0 * SC - h - 0.06), (x1, y1 * SC + h + 0.06), color="muted", width=0.6)
    for top in TOPS:
        x, y = POS[name(top)]
        y *= SC
        rows = [sorted(top), sorted(set(range(1, 5)) - top)]
        for i, row in enumerate(rows):
            yy = y + h - i * h
            c.segment((x - w / 2, yy), (x + w / 2, yy), color="ink", width=0.6)
            c.label((x, yy - h / 2), r"\ ".join(str(a) for a in row), pos="center", size="footnotesize")
        c.segment((x - w / 2, y - h), (x + w / 2, y - h), color="ink", width=0.6)
