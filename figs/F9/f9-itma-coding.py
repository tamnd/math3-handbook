"""F9, Chapter 9, fig:itma-coding. The set X of the nodes that end in 1, and four branches."""

from mhb.figlib import FULL, figure

DEPTH = 4
BRANCHES = [("0000", r"000\dots", "never"), ("0101", r"0101\dots", "infinitely often"),
            ("1000", r"1000\dots", "once"), ("1111", r"111\dots", "infinitely often")]


def at(s):
    n = len(s)
    return ((int(s, 2) + 0.5 if n else 0.5) / 2 ** n * 12.6, -1.05 * n)


def meets(s):
    return sum(ch == "1" for ch in s)


assert [meets(s) for s, _, _ in BRANCHES] == [0, 2, 1, 4]     # the caption: 0 times, again and again, once, always

ALT = ("The binary tree with the root at the top and four further levels. The nodes that end in 1 are filled squares, "
       "the other nodes are small open circles. Four branches are thick. The leftmost one, 000 and so on, has no "
       "square. The branch 0101 and so on has a square at every second level. The branch 1000 and so on has one "
       "square, on the first level. The rightmost one, 111 and so on, has squares on all levels below the root.")


@figure("f9-itma-coding", size=(FULL * 0.95, 2.5), alt=ALT)
def coding(c):
    nodes = [""] + [format(i, f"0{n}b") for n in range(1, DEPTH + 1) for i in range(2 ** n)]
    for s in nodes:
        if s:
            c.segment(at(s[:-1]), at(s), color="muted", width=0.4)
    for s, _, _ in BRANCHES:
        c.polyline([at(s[:n]) for n in range(DEPTH + 1)], color="accent", width=1.7)
    for s in nodes:
        x, y = at(s)
        if s.endswith("1"):
            h = 0.11
            c.polygon([(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)], color="ink", width=0.6,
                      fill="ink")
        else:
            c.point((x, y), r=1.8, hollow=True)
    for s, name, words in BRANCHES:
        x, y = at(s)
        c.label((x, y - 0.42), name, pos="center", size="footnotesize")
        c.text((x, y - 0.85), words, size="scriptsize", color="accent")
