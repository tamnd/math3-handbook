"""P5, Chapter 6, fig:lziv-tree. The tree of the phrases of the text 1011010100010 after two, four and seven phrases.

The program parses the text and draws the nodes of the first phrases. It checks the seven phrases of the text.
"""

from mhb.figlib import FULL, figure, tint

TEXT, STAGES, R = "1011010100010", (2, 4, 7), 0.21


def parse(text):
    phrases, w = [], ""
    for a in text:
        w += a
        if w not in phrases:
            phrases.append(w)
            w = ""
    assert w == ""
    return phrases


PHRASES = parse(TEXT)
assert PHRASES == ["1", "0", "11", "01", "010", "00", "10"]
assert all(w[:-1] in ("", *PHRASES[:j]) for j, w in enumerate(PHRASES))


def place(w):
    """A step to the left for a 0 and to the right for a 1, each time half as wide."""
    return sum((1 if a == "1" else -1) * 1.0 / 2**i for i, a in enumerate(w)), -0.85 * len(w)


ALT = ("Three trees with the root 0 at the top. A line to the left has the label 0, and a line to the right has the "
       "label 1. Left: below the root the node 2 at the left and the node 1 at the right. Middle: also the node 4 to "
       "the right below 2, and the node 3 to the right below 1. Right: also the node 6 to the left below 2, the node 5 "
       "to the left below 4, and the node 7 to the left below 1. In each tree the new nodes have a colour.")


@figure("p5-lziv-tree", size=(FULL, 2.2), panels=3, alt=ALT)
def tree(*panels):
    for i, (c, n) in enumerate(zip(panels, STAGES)):
        old = STAGES[i - 1] if i else 0
        for j, w in enumerate(PHRASES[:n], 1):
            p, q = place(w[:-1]), place(w)
            c.segment(p, q, color="ink", width=0.8, layer=0)
            c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), w[-1], pos="left" if w[-1] == "0" else "right",
                    size="footnotesize", gap=3)
        for j, w in enumerate(["", *PHRASES[:n]]):
            c.circle(place(w), R, color="ink", width=0.8, fill=tint("accent", 0.75) if j > old else "white")
            c.label(place(w), str(j), pos="center", size="footnotesize")
        c.view(-1.75, 1.75, -2.85, 0.3)
        c.caption = ("two phrases", "four phrases", "seven phrases")[i]
