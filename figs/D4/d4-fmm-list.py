"""D4, Chapter 1, fig:fmm-list. A random split of the colors lists K_{4,4}.

Each vertex of K_{4,4} has a list of 3 colors from {0, ..., 5}: the left lists are {0, 1, 2}, {0, 3, 4}, {1, 3, 5},
{2, 4, 5} and the right lists {0, 1, 3}, {0, 2, 5}, {1, 4, 5}, {2, 3, 4}, as in the test of examples/D4/propertyb.
A split sends each color to the left side or to the right side; a vertex is bad when no color of its list went to
its side. Panel (a) shows a split with no bad vertex and the coloring it gives: each vertex takes the least color of
its list on its side. Panel (b) counts the 64 splits by their number of bad vertices; the mean is 8 / 2^3 = 1. The
program checks the proper coloring, the mean 1 and that 19 of the 64 splits have no bad vertex.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

LEFT = [{0, 1, 2}, {0, 3, 4}, {1, 3, 5}, {2, 4, 5}]
RIGHT = [{0, 1, 3}, {0, 2, 5}, {1, 4, 5}, {2, 3, 4}]


def bad(split):
    side = {c for c in range(6) if split >> c & 1}
    return sum(1 for L in LEFT if not (L & side)) + sum(1 for R in RIGHT if R <= side)


HIST = [0] * 9
for s in range(64):
    HIST[bad(s)] += 1
assert HIST[0] == 19 and Fraction(sum(i * h for i, h in enumerate(HIST)), 64) == 1
GOOD = next(s for s in range(64) if bad(s) == 0)
SIDE = {c for c in range(6) if GOOD >> c & 1}
CL = [min(L & SIDE) for L in LEFT]
CR = [min(R - SIDE) for R in RIGHT]
for i in range(4):
    for j in range(4):
        assert CL[i] != CR[j]


def fmt(s):
    return r"\{" + ",".join(str(c) for c in sorted(s)) + r"\}"


ALT = ("Two panels. (a) Four vertices on the left and four on the right, every left vertex joined to every right "
       "vertex, each with its list of three colors written beside it and the color it receives marked. The colors "
       "sent to the left are named above. (b) A bar chart of the 64 splits by their number of bad vertices, from 0 "
       "to 4, of heights 19, 30, 13, 0 and 2, with the mean 1 marked by a dashed line.")


@figure("d4-fmm-list", size=(FULL, 2.4), panels=2, share=False, aspect="auto", ratios=(1.3, 1), alt=ALT)
def lists(a, b):
    for i in range(4):
        for j in range(4):
            a.segment((0, -i), (3, -j), color="light", width=0.5)
    for i in range(4):
        a.point((0, -i), fmt(LEFT[i]) + r"\to " + str(CL[i]), pos="left", color="series1", r=2.4,
                lcolor="ink", size="footnotesize")
        a.point((3, -i), str(CR[i]) + r"\leftarrow " + fmt(RIGHT[i]), pos="right", color="series2", r=2.4,
                lcolor="ink", size="footnotesize")
    a.label((1.5, 0.7), r"\text{left colors } " + fmt(SIDE), size="footnotesize")
    a.caption = "a split with no bad vertex"
    b.axes(-0.7, 4.7, 0, 10, xlabel="", ylabel="", xticks=[0, 1, 2, 3, 4], yticks=[10 / 3, 20 / 3, 10],
           yticklabels=["10", "20", "30"], origin=(-0.7, 0), zero="", over=0.5)
    for i, h in enumerate(HIST[:5]):
        if h:
            b.region([(i - 0.3, 0), (i + 0.3, 0), (i + 0.3, h / 3), (i - 0.3, h / 3)], color="series1",
                     edge="series1", width=0.5)
            b.label((i, h / 3), str(h), pos="above", size="footnotesize")
    assert sum(HIST[5:]) == 0
    b.segment((1, 0), (1, 10.2), color="series2", dash="dashed", width=0.8)
    b.caption = "splits by the number of bad vertices"
