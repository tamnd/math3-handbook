"""P2, Chapter 11, fig:anova-interaction (05-anova-two-way.md). Interaction plots: parallel lines and crossing gaps.

Left: made-up cell means 7, 9, 8 and 11, 13, 12 with no interaction (every gamma is 0). Right: the cell means 7, 10,
8 and 11, 13, 16 of Minh's example, with the interactions +-0.5, +-1 and -+1.5. The program checks both.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

LEFT = np.array([[7.0, 9, 8], [11, 13, 12]])
RIGHT = np.array([[7.0, 10, 8], [11, 13, 16]])


def gamma(m):
    return m - m.mean(axis=1, keepdims=True) - m.mean(axis=0, keepdims=True) + m.mean()


assert np.allclose(gamma(LEFT), 0)
assert np.allclose(gamma(RIGHT), [[0.5, 1, -1.5], [-0.5, -1, 1.5]])
ALT = ("Two panels of cell means against the level of B, 1 to 3, with one line for each of two levels of A. Left: "
       "the lines are parallel, 4 apart. Right: Minh's means, the gap between the lines is 4, 3 and 8.")


@figure("p2-anova-interaction", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def interaction(a, b):
    for p, m, cap in ((a, LEFT, "no interaction"), (b, RIGHT, "interaction")):
        p.axes(0.6, 3.4, 5, 17, xlabel=r"\text{level of } B", ylabel=r"\text{mean}", xticks=[1, 2, 3],
               yticks=[6, 9, 12, 15], origin=(0.6, 5), zero="", over=0.2)
        for i, col in enumerate(("series1", "series2")):
            p.polyline([(j + 1, m[i, j]) for j in range(3)], color=col, width=style.CURVE)
            for j in range(3):
                p.point((j + 1, m[i, j]), color=col, r=1.5)
            p.label((3, m[i, 2]), rf"A_{i + 1}", pos="right", size="scriptsize", color=col)
        p.caption = cap
