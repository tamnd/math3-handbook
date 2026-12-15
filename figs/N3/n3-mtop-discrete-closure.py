"""N3, Chapter 2, fig:mtop-discrete-closure.

Left: five points with the discrete metric. The open ball B(x, 1) is {x}, which is closed, so it is its own closure;
the closed ball of radius 1 about x is the whole set. Right: X = [0, 1] u {2} with the distance of the line. The ball
B(1, 1) is (0, 1], its closure in X is [0, 1], and the closed ball of radius 1 about 1 is [0, 1] u {2}.

The method: the program computes both balls in each space, on the five points and on a fine sample of X.
"""

import numpy as np

from mhb.figlib import FULL, figure

PTS = {"x": (0.0, 0.0), "a": (1.0, 0.5), "b": (0.6, -0.8), "c": (-0.9, -0.5), "e": (-0.7, 0.8)}


def disc(p, q):
    return 0 if p == q else 1


assert [k for k in PTS if disc("x", k) < 1] == ["x"]
assert [k for k in PTS if disc("x", k) <= 1] == list(PTS)
X = list(np.linspace(0, 1, 101)) + [2.0]
ball = [t for t in X if abs(t - 1) < 1]
cball = [t for t in X if abs(t - 1) <= 1]
assert min(ball) > 0 and 2.0 not in ball and 2.0 in cball and 0.0 in cball
ALT = ("Two panels. Left: five dots, one at the centre labelled x and four around it. A small solid circle about x "
       "is labelled B(x, 1) = closure = {x}, and a large dashed circle around all five dots is labelled closed ball. "
       "Right: a number line from 0 to 2. A thick segment runs from a hollow dot at 0 to a filled dot at 1, the ball "
       "B(1, 1). Below it a bracket marks [0, 1], the closure. A filled dot at 2 is isolated. A bracket above the "
       "line from 0 to 2 marks the closed ball [0, 1] together with the point 2.")


@figure("n3-mtop-discrete-closure", size=(FULL, 1.9), panels=2, share=False, ratios=(1, 1.4), alt=ALT)
def dclosure(a, b):
    a.view(-1.6, 1.6, -1.6, 1.3)
    a.circle((0, 0), 1.25, color="muted", width=0.6, dash="dashed")
    a.circle((0, 0), 0.22, color="series1", width=0.9)
    for k, p in PTS.items():
        a.point(p, k if k != "x" else None, pos="right", color="series1" if k == "x" else "ink")
    a.label((0, -0.22), "x", pos="below", color="series1")
    a.label((0, 0.5), r"\overline{B(x, 1)} = \{x\}", pos="center", size="footnotesize")
    a.label((0, -1.25), r"\overline{B}(x, 1) = X", pos="below", size="footnotesize", color="muted")
    a.caption = "discrete metric"

    b.view(-0.4, 2.4, -0.9, 0.9)
    b.number_line(0, 2, step=1, labels=True, over=0.2)
    b.segment((0, 0), (1, 0), color="series1", width=2.2)
    b.point((0, 0), color="series1", hollow=True)
    b.point((1, 0), color="series1")
    b.point((2, 0), color="series2")
    b.brace((0, 0.3), (2, 0.3), r"\overline{B}(1, 1) = [0, 1] \cup \{2\}", size="footnotesize")
    b.brace((1, -0.45), (0, -0.45), r"\overline{B(1, 1)} = [0, 1]", size="footnotesize")
    b.caption = r"$X = [0, 1] \cup \{2\}$"
