"""F9, Chapter 9, fig:itma-almost-disjoint. Two branches of the binary tree with three common nodes."""

from mhb.figlib import FULL, figure, tint

DEPTH = 5
X, Y = "01001", "01110"


def at(s):
    n = len(s)
    return ((int(s, 2) + 0.5 if n else 0.5) / 2 ** n * 12.0, -0.95 * n)


AX = [X[:n] for n in range(DEPTH + 1)]
AY = [Y[:n] for n in range(DEPTH + 1)]
COMMON = [s for s in AX if s in AY]
assert COMMON == ["", "0", "01"]                              # the caption

ALT = ("The binary tree with the root at the top and five further levels. Two branches are thick. They run together "
       "through the root, the node 0 and the node 01, which are marked by large points. Then one goes on to 010 and "
       "the other one to 011, and they do not meet again.")


@figure("f9-itma-almost-disjoint", size=(FULL * 0.9, 2.5), alt=ALT)
def almost_disjoint(c):
    for n in range(DEPTH):
        for i in range(2 ** n):
            s = format(i, f"0{n}b") if n else ""
            for d in "01":
                c.segment(at(s), at(s + d), color="muted", width=0.4)
    c.polyline([at(s) for s in AY[2:]], color="ink", width=1.6)
    c.polyline([at(s) for s in AX[2:]], color="accent", width=1.6)
    c.polyline([at(s) for s in COMMON], color="accent", width=2.6)
    for s in AX[3:]:
        c.point(at(s), r=2.0, color="accent")
    for s in AY[3:]:
        c.point(at(s), r=2.0)
    for s in COMMON:
        c.point(at(s), r=3.2, color="accent")
    c.label((at("")[0], 0.1), r"\emptyset", pos="above", size="footnotesize")
    c.label(at("0"), "0", pos="left", size="footnotesize", gap=6)
    c.label(at("01"), "01", pos="right", size="footnotesize", gap=7)
    c.label((at(X)[0], at(X)[1] - 0.1), r"A_x,\ x = 01001\dots", pos="below", size="footnotesize", color="accent")
    c.label((at(Y)[0] + 0.55, at(Y)[1] - 0.1), r"A_y,\ y = 01110\dots", pos="below", size="footnotesize")
