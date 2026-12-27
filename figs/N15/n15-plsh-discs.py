"""N15, Chapter 4, fig:plsh-discs. Two families of discs that leave a domain.

The program checks that all upper ends lie in the domain, and that the last disc of each family leaves it.
"""

import numpy as np

from mhb.figlib import WIDE, figure

A, B, C = 0.4, 0.6, 0.8
X = (0.12, 0.35, 0.58, 0.8)


def in_hartogs(x, y):
    return (x < 1) & (y < 1) & ((x < A) | (y > B))


def in_shell(x, y):
    return (np.hypot(x, y) > 0.5) & (np.hypot(x, y) < 1)


assert all(in_hartogs(x, C) for x in X) and [bool(in_hartogs(x, 0)) for x in X] == [True, True, False, False]
XS = (0.6, 0.55, 0.5)
y = np.linspace(0, 0.5, 51)
assert all(in_shell(x, 0.5) for x in XS) and np.all(in_shell(0.55, y)) and np.all(in_shell(0.6, y))
assert np.isclose(np.hypot(0.5, 0), 0.5) and np.hypot(0.75, 0.62) < 1

ALT = ("Two charts with the axes |z| and |w|. Left: an L-shaped region is filled, the part left of 0.4 and the part "
       "above 0.6. Four vertical segments go from the horizontal axis up to the height 0.8, where they end in dots. "
       "The last two cross the empty rectangle. Right: the region outside a quarter circle of radius 0.5 is filled. "
       "Three segments of height 0.5 stand at 0.6, 0.55 and 0.5. The last one starts at the end of the quarter "
       "circle.")


@figure("n15-plsh-discs", size=(WIDE, 2.3), panels=2, share=False, alt=ALT)
def discs(a, b):
    a.view(-0.2, 1.3, -0.2, 1.25)
    a.region([(0, 0), (A, 0), (A, B), (1, B), (1, 1), (0, 1)], k=0.84, edge="accent", width=0.8)
    a.axes(0, 1.08, 0, 1.08, xlabel=r"\lvert z \rvert", ylabel=r"\lvert w \rvert", xticks=(), yticks=(), zero="",
           over=0.06)
    for x, s in ((A, "0.4"), (1, "1")):
        a.label((x, 0), s, pos="below", size="footnotesize")
    for yy, s in ((B, "0.6"), (1, "1")):
        a.label((0, yy), s, pos="left", size="footnotesize")
    for x in X:
        a.path([(x, 0), (x, C)], color="ink", width=1.0)
        a.point((x, C), r=1.7)
    a.arrow((0.4, 0.9), (0.72, 0.9), color="muted", width=0.7)
    t = np.linspace(np.pi / 2, 0, 41)
    arc = list(map(tuple, np.column_stack([0.5 * np.cos(t), 0.5 * np.sin(t)])))
    b.view(-0.13, 0.93, -0.14, 0.82)
    b.region([*arc, (0.75, 0), (0.75, 0.62), (0, 0.62)], k=0.84)
    b.path(arc, color="accent", width=1.0)
    b.axes(0, 0.78, 0, 0.66, xlabel=r"\lvert z \rvert", ylabel=r"\lvert w \rvert", xticks=(), yticks=(), zero="",
           over=0.04)
    b.label((0.5, 0), "0.5", pos="below", size="footnotesize")
    b.label((0, 0.5), "0.5", pos="left", size="footnotesize")
    for x in XS:
        b.path([(x, 0), (x, 0.5)], color="ink", width=1.0)
        b.point((x, 0.5), r=1.7)
    b.arrow((0.66, 0.56), (0.46, 0.56), color="muted", width=0.7)
    a.caption, b.caption = "a Hartogs figure", "a part of the shell"
